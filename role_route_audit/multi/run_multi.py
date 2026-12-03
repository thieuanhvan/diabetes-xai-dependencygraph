"""Role-and-route audit on two more public clinical datasets (03/12/2026).

Datasets: UCI Heart Disease (Cleveland) and UCI Chronic Kidney Disease.
Model: XGBoost. Generators: DiCE random, DiCE genetic, and a nearest-instance
generator in the style of NICE (Brughmans et al., 2024) implemented here, so
that one generator does not come from DiCE.
Declared action set: everything except demographics (age, sex), which is how
the published papers using such data declare it.
Usage: python run_multi.py <dataset> <config> <seed> [genetic_timeout_s]
  dataset: heart | ckd    config: declared | indicators_locked
Writes multi/out/<dataset>_<config>_<seed>_<generator>.csv (one row per change)
and ..._index.csv (one row per counterfactual).
"""
import sys, json, warnings
from pathlib import Path
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
H = Path(__file__).parent
EXT = H.parent / "external_data"
OUT = H / "out"; OUT.mkdir(exist_ok=True)

def load(name):
    if name == "heart":
        cols = ["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal","num"]
        d = pd.read_csv(EXT / "uci_heart/processed.cleveland.data", header=None, names=cols, na_values="?").dropna()
        d["y"] = (d.num > 0).astype(int); d = d.drop(columns="num")
        cont = ["age","trestbps","chol","thalach","oldpeak"]
        immut = ["age","sex"]
    else:
        d = pd.read_csv(EXT / "uci_ckd/ckd_data.csv")
        for c in d.columns:
            if d[c].dtype == object: d[c] = d[c].astype(str).str.strip().replace({"nan": np.nan, "NaN": np.nan})
        d["y"] = d["class"].map(lambda s: 0 if str(s).startswith("notckd") else 1)
        d = d.drop(columns="class")
        binmap = {"normal":0,"abnormal":1,"notpresent":0,"present":1,"no":0,"yes":1,"good":0,"poor":1}
        cat = ["rbc","pc","pcc","ba","htn","dm","cad","appet","pe","ane"]
        for c in cat: d[c] = d[c].map(binmap)
        cont = ["age","bp","sg","al","su","bgr","bu","sc","sod","pot","hemo","pcv","wbcc","rbcc"]
        for c in cont: d[c] = pd.to_numeric(d[c], errors="coerce")
        for c in cont: d[c] = d[c].fillna(d[c].median())
        for c in cat: d[c] = d[c].fillna(d[c].mode()[0])
        immut = ["age"]
    feats = [c for c in d.columns if c != "y"]
    for c in feats:
        if c not in cont: d[c] = d[c].astype(int)
    return d.reset_index(drop=True), feats, cont, immut

def _tofloat(X):
    return X.astype(float)

TIMEOUT = 0
_C = {}

def _init_child(name, config, seed):
    """Rebuild the same split, model and genetic explainer inside the child process."""
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import FunctionTransformer
    from xgboost import XGBClassifier
    import dice_ml
    warnings.filterwarnings("ignore")
    roles = json.load(open(H / "roles_multi.json"))[name]["roles"]
    d, feats, cont, immut = load(name)
    np.random.seed(seed)
    tr, te = train_test_split(d, test_size=0.3, stratify=d.y, random_state=seed)
    m = XGBClassifier(n_estimators=200, max_depth=3, learning_rate=0.1, subsample=0.9, random_state=seed, n_jobs=1, eval_metric="logloss")
    m.fit(tr[feats], tr.y)
    vary = [f for f in feats if f not in immut]
    if config == "indicators_locked": vary = [f for f in vary if roles[f] != "indicator"]
    dd = dice_ml.Data(dataframe=tr[feats + ["y"]], continuous_features=cont, outcome_name="y")
    dm = dice_ml.Model(model=Pipeline([("cast", FunctionTransformer(_tofloat)), ("m", m)]), backend="sklearn")
    _C.update(exp=dice_ml.Dice(dd, dm, method="genetic"), q=te[m.predict(te[feats]) == 1][feats].reset_index(drop=True), vary=vary)

def _child_genetic(i):
    r = _C["exp"].generate_counterfactuals(_C["q"].iloc[[i]], total_CFs=5, desired_class=0, features_to_vary=_C["vary"])
    return r.cf_examples_list[0].final_cfs_df

def main(name, config, seed):
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import roc_auc_score
    from xgboost import XGBClassifier
    import dice_ml
    roles = json.load(open(H / "roles_multi.json"))[name]["roles"]
    d, feats, cont, immut = load(name)
    rng = np.random.default_rng(seed); np.random.seed(seed)
    tr, te = train_test_split(d, test_size=0.3, stratify=d.y, random_state=seed)
    m = XGBClassifier(n_estimators=200, max_depth=3, learning_rate=0.1, subsample=0.9, random_state=seed, n_jobs=1, eval_metric="logloss")
    m.fit(tr[feats], tr.y)
    auc = roc_auc_score(te.y, m.predict_proba(te[feats])[:, 1])
    vary = [f for f in feats if f not in immut]
    if config == "indicators_locked": vary = [f for f in vary if roles[f] != "indicator"]
    q = te[m.predict(te[feats]) == 1][feats].reset_index(drop=True)
    meta = dict(dataset=name, config=config, seed=seed, auc=round(auc, 4), n_train=len(tr), n_test=len(te), n_query=len(q), vary=vary)
    dd = dice_ml.Data(dataframe=tr[feats + ["y"]], continuous_features=cont, outcome_name="y")
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import FunctionTransformer
    wrapped = Pipeline([("cast", FunctionTransformer(_tofloat)), ("m", m)])   # DiCE passes categorical columns as strings
    dm = dice_ml.Model(model=wrapped, backend="sklearn")
    res = {}
    meta["genetic_timeout_s"] = TIMEOUT; meta["genetic_timeouts"] = []
    for gen in ("random", "genetic"):
        exp = dice_ml.Dice(dd, dm, method=gen)
        rows = []
        pool = None
        for i in range(len(q)):
            x = q.iloc[[i]]
            if gen == "genetic" and TIMEOUT:
                # DiCE genetic can loop without end when no counterfactual exists in a small
                # search space; each query runs in a child process killed after TIMEOUT seconds.
                import multiprocessing as mp
                if pool is None: pool = mp.Pool(1, initializer=_init_child, initargs=(name, config, seed))
                try:
                    cf = pool.apply_async(_child_genetic, (i,)).get(timeout=TIMEOUT)
                except mp.TimeoutError:
                    pool.terminate(); pool = None; meta["genetic_timeouts"].append(i); cf = None
                except Exception:
                    cf = None
            else:
                try:
                    r = exp.generate_counterfactuals(x, total_CFs=5, desired_class=0, features_to_vary=vary, random_seed=seed) if gen == "random" else \
                        exp.generate_counterfactuals(x, total_CFs=5, desired_class=0, features_to_vary=vary)
                    cf = r.cf_examples_list[0].final_cfs_df
                except Exception:
                    cf = None
            if cf is None or len(cf) == 0: continue
            for k in range(len(cf)): rows.append((i, k, cf.iloc[k][feats].astype(float).values))
        if pool is not None: pool.terminate()
        res[gen] = rows
    # nearest-instance generator (NICE-style, sparsity variant)
    pool = tr[m.predict(tr[feats]) == 0][feats].reset_index(drop=True)
    rngf = {f: (d[f].max() - d[f].min()) or 1 for f in feats}
    def dist(x, P):
        D = np.zeros(len(P))
        for f in feats:
            D += (np.abs(P[f].values - x[f]) / rngf[f]) if f in cont else (P[f].values != x[f]).astype(float)
        return D
    rows = []
    for i in range(len(q)):
        x = q.iloc[i]; P = pool.copy()
        for f in immut: P = P[P[f] == x[f]] if f not in cont else P   # keep demographic-compatible pool where possible
        if len(P) == 0: P = pool
        nn = np.argsort(dist(x, P))[:5]
        for k, j in enumerate(nn):
            z = x.copy(); nb = P.iloc[j]
            cand = [f for f in vary if z[f] != nb[f]]
            while m.predict(pd.DataFrame([z[feats]]))[0] == 1 and cand:
                best, bp = None, 2
                for f in cand:
                    zz = z.copy(); zz[f] = nb[f]
                    p = m.predict_proba(pd.DataFrame([zz[feats]]))[0, 1]
                    if p < bp: best, bp = f, p
                z[best] = nb[best]; cand.remove(best)
            if m.predict(pd.DataFrame([z[feats]]))[0] == 0:
                rows.append((i, k, z[feats].astype(float).values))
    res["nearest"] = rows
    for gen, rows in res.items():
        ch, ix = [], []
        for i, k, v in rows:
            x = q.iloc[i][feats].astype(float).values
            pred = int(m.predict(pd.DataFrame([v], columns=feats))[0])
            changed = [(feats[j], x[j], v[j]) for j in range(len(feats)) if abs(v[j] - x[j]) > 1e-6]
            ix.append(dict(query_i=i, cf_k=k, valid=int(pred == 0), n_changes=len(changed)))
            for f, a, b in changed: ch.append(dict(query_i=i, cf_k=k, feature=f, x_before=a, x_after=b, delta=b - a))
        stem = f"{name}_{config}_{seed}_{gen}"
        pd.DataFrame(ch, columns=["query_i","cf_k","feature","x_before","x_after","delta"]).to_csv(OUT / f"{stem}.csv", index=False)
        pd.DataFrame(ix, columns=["query_i","cf_k","valid","n_changes"]).to_csv(OUT / f"{stem}_index.csv", index=False)
    json.dump(meta, open(OUT / f"{name}_{config}_{seed}_meta.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in meta.items() if k != "vary"}), {g: len(r) for g, r in res.items()})

if __name__ == "__main__":
    if len(sys.argv) > 4: TIMEOUT = int(sys.argv[4])   # optional per-query limit (s) for DiCE genetic
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
