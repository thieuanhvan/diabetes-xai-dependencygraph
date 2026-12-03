"""Audit the counterfactuals from run_multi.py (03/12/2026, revised after round-6 review).

Roles and edges: external_data/route_edges_heart_ckd_20261203.json (guideline-sourced;
heart has no edge into an indicator, CKD five, all from treatable sources). Neither dataset has a
lever, so routes can only come from treatable features.
Main reading (revised after round-7 review): a route source must move in the treatment direction
(decrease); diagnoses (hypertension, diabetes, anaemia) are coded as indicators, because treatment
does not remove a diagnosis and Study 2 counts switching a diagnosis off as indicator targeting.
Sensitivity reading: diagnoses as treatable sources, any direction (the edges as listed).

Per dataset x generator (declared action set, five seeds):
  - every change written by run_multi.py counts (|delta| > 1e-6; no other filter);
  - unsupported share of valid counterfactuals, pooled over seeds, with a 95% CI from a
    bootstrap that resamples patient records (a record that is a query in several seeds
    is one cluster);
  - random-selection baseline: each counterfactual keeps its number of changed features,
    which are redrawn uniformly from the features allowed to vary (200 draws);
  - sensitivity: kidney diagnoses as treatable route sources, direction ignored;
  - counterfactuals that change a role-immutable feature, outcome-defining share, people
    with no counterfactual.
Existence check (indicators locked): for every query, an exhaustive grid over the observed
values of the treatable features (all other features at the person's values) says whether
any combination flips the prediction. This replaces the generator-based count, which
depends on the DiCE genetic time limit.
"""
import json, sys, itertools
from pathlib import Path
import numpy as np, pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
H = Path(__file__).parent
G = json.load(open(H.parent / "external_data/route_edges_heart_ckd_20261203.json", encoding="utf-8"))
SEEDS = [42, 123, 2024, 7, 31337]
sys.path.insert(0, str(H))
from run_multi import load
OUTCOME_DEF = {"ckd": {"sc", "al"}, "heart": {"ca"}}   # heart label is angiographic; ca = vessels seen on fluoroscopy

def roles_for(ds, variant):
    r = {f: ("indicator" if v.startswith("indicator") else v) for f, v in G[ds]["roles"].items()}
    edges = {(e["u"], e["v"]) for e in G[ds]["edges"]}
    directional = variant == "main"
    if variant == "main" and ds == "ckd":
        for f in ("htn", "dm", "ane"): r[f] = "indicator"
        edges = {(u, v) for u, v in edges if r[u] == "treatable"}
    return r, edges, directional

def unsup_of(s, r, edges, delta=None):
    """s: changed features; delta: feature -> change, used when sources must decrease."""
    ind = {f for f in s if r[f] == "indicator"}
    src = {f for f in s if r[f] in ("lever", "treatable") and (delta is None or delta[f] < 0)}
    return any(not any((u, v) in edges for u in src) for v in ind), bool(ind) and not src

_Q = {}
def queries(ds, seed):
    """Rebuild the split and model of run_multi.py to recover record ids and the model."""
    if (ds, seed) in _Q: return _Q[(ds, seed)]
    from sklearn.model_selection import train_test_split
    from xgboost import XGBClassifier
    d, feats, cont, immut = load(ds)
    tr, te = train_test_split(d, test_size=0.3, stratify=d.y, random_state=seed)
    m = XGBClassifier(n_estimators=200, max_depth=3, learning_rate=0.1, subsample=0.9, random_state=seed, n_jobs=1, eval_metric="logloss")
    m.fit(tr[feats], tr.y)
    q = te[m.predict(te[feats]) == 1][feats]
    _Q[(ds, seed)] = (q, m, d, feats)
    return _Q[(ds, seed)]

def audit(ds, seed, gen, rng):
    stem = H / "out" / f"{ds}_declared_{seed}_{gen}"
    c, ix = pd.read_csv(f"{stem}.csv"), pd.read_csv(f"{stem}_index.csv")
    meta = json.load(open(H / "out" / f"{ds}_declared_{seed}_meta.json"))
    q, *_ = queries(ds, seed)
    assert len(q) == meta["n_query"], (ds, seed, len(q), meta["n_query"])
    rec = list(q.index)
    vary = list(meta["vary"])
    S = c.groupby(["query_i", "cf_k"]).feature.apply(set).to_dict()
    DL = {k: dict(zip(g.feature, g.delta)) for k, g in c.groupby(["query_i", "cf_k"])}
    R0, E0, _ = roles_for(ds, "main"); R1, E1, _ = roles_for(ds, "sens")
    rows = []
    for _, x in ix.iterrows():
        s = S.get((x.query_i, x.cf_k), set())
        dl = DL.get((x.query_i, x.cf_k), {})
        u0, f0 = unsup_of(s, R0, E0, dl); u1, _ = unsup_of(s, R1, E1)
        n = len(s)
        # random-selection baseline: n features drawn uniformly from those free to vary, each moved
        # in the treatment direction (most favourable to finding a route), 200 draws
        ch = np.mean([unsup_of(set(rng.choice(vary, n, replace=False)), R0, E0)[0] for _ in range(200)]) if n else 0.0
        rows.append(dict(rec=f"{ds}_{rec[x.query_i]}", seed=seed, valid=x.valid, n=n, unsup=u0, unsup_sens=u1, fully=f0,
                         chance=ch, outdef=bool(s & OUTCOME_DEF[ds]), immut=any(R0[f] == "immutable" for f in s),
                         outside_vary=any(f not in vary for f in s)))
    d = pd.DataFrame(rows, columns=["rec", "seed", "valid", "n", "unsup", "unsup_sens", "fully", "chance", "outdef", "immut", "outside_vary"])
    return d, dict(n_query=meta["n_query"], no_cf=meta["n_query"] - ix.query_i.nunique(), auc=meta["auc"])

def cluster_boot(v, col, B=2000, seed=0):
    g = v.groupby("rec")[col].agg(["sum", "count"]); a, b = g["sum"].values, g["count"].values
    rng = np.random.default_rng(seed); n = len(g)
    st = [a[i].sum() / b[i].sum() for i in (rng.integers(0, n, n) for _ in range(B))]
    return [float(x) for x in np.quantile(st, [0.025, 0.975])]

def grid_exists(ds, seed):
    """People for whom no combination of treatable-feature values (observed values) flips the prediction."""
    q, m, d, feats = queries(ds, seed)
    R, _, _ = roles_for(ds, "main")
    tf = [f for f in feats if R[f] == "treatable"]   # all other features, including role-immutable ones, held at the person's values
    vals = [np.sort(d[f].unique()) for f in tf]
    grid = pd.DataFrame(list(itertools.product(*vals)), columns=tf)
    none = 0
    for _, x in q.iterrows():
        X = pd.DataFrame(np.repeat(x.values[None, :], len(grid), 0), columns=feats)
        for f in tf: X[f] = grid[f].values
        if (m.predict(X[feats]) == 0).sum() == 0: none += 1
    return dict(n_query=len(q), no_recourse=none, treatable=tf, grid_size=len(grid))

def locked_runs(ds, gen):
    """Generator output with indicators locked (descriptive; DiCE genetic had a time limit)."""
    out = []
    for s in SEEDS:
        p = H / "out" / f"{ds}_indicators_locked_{s}_meta.json"
        if not p.exists(): continue
        meta = json.load(open(p)); ix = pd.read_csv(H / "out" / f"{ds}_indicators_locked_{s}_{gen}_index.csv")
        out.append(dict(seed=s, timeout_s=meta.get("genetic_timeout_s"), timeouts=len(meta.get("genetic_timeouts", [])),
                         n_query=meta["n_query"], no_cf=meta["n_query"] - ix.query_i.nunique()))
    return out

if __name__ == "__main__":
    rng = np.random.default_rng(20261203)
    res = {}
    for ds in ("heart", "ckd"):
        for gen in ("random", "genetic", "nearest"):
            parts, per = [], []
            for s in SEEDS:
                d, meta = audit(ds, s, gen, rng); parts.append(d); per.append(meta)
            D = pd.concat(parts); V = D[D.valid == 1]
            res[f"{ds}|{gen}"] = dict(
                n_cf=len(D), valid=len(V), n_query=[p["n_query"] for p in per], no_cf_declared=[p["no_cf"] for p in per],
                auc_mean=float(np.mean([p["auc"] for p in per])), changes_per_cf=float(D.n.mean()),
                outside_vary=int(D.outside_vary.sum()), role_immutable_cf=int(V.immut.sum()),
                unsup=float(V.unsup.mean()), unsup_ci=cluster_boot(V, "unsup"), chance=float(V.chance.mean()),
                unsup_sens=float(V.unsup_sens.mean()), unsup_sens_ci=cluster_boot(V, "unsup_sens"),
                fully=int(V.fully.sum()), outdef=float(V.outdef.mean()), n_records=int(V.rec.nunique()),
                locked_runs=locked_runs(ds, gen))
        res[f"{ds}|grid"] = [dict(seed=s, **grid_exists(ds, s)) for s in SEEDS]
    json.dump(res, open(H / "multi_results.json", "w"), indent=1, default=float)
    for k, r in res.items():
        if k.endswith("grid"):
            print(k, [(g["seed"], g["no_recourse"], g["n_query"]) for g in r], r[0]["treatable"], r[0]["grid_size"])
        else:
            print(k, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in r.items() if a != "locked_runs"})
