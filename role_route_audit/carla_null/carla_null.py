"""P7 step 1 (02/12/2026): CARLA-style violation + Ustun feasibility + reliance-weighted null
on the 1,000 FAIR counterfactuals (raw_cf_changes.csv / raw_cf_index.csv)."""
import os, sys, json
from pathlib import Path
import numpy as np, pandas as pd, yaml
DG = Path(__file__).resolve().parents[2]
REPO = Path(os.environ.get("CF_REPO", "../diabetes-xai-counterfactual")).resolve()
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(DG / "src"))
os.chdir(REPO)
from src.pipelines.data.loader import load_dataset
from src.pipelines.models.xgb_train import XGBConfig, train_xgb
from src.pipelines.preprocessing.pipeline import get_train_test_split
from src.utils.seed import seed_everything
from depgraph.nodes import DIRECTION, TIER
import xgboost as xgb

OUT = Path(__file__).parent
chg = pd.read_csv(DG / "outputs/raw_cf_changes.csv")
idx = pd.read_csv(DG / "outputs/raw_cf_index.csv")

# ---- 1. CARLA constraint violation under the audited taxonomy
def violates(r):
    d = DIRECTION[r.feature]
    if d == "immutable": return 1
    if d == "monotonic_up" and r.delta < 0: return 1
    if d == "monotonic_down" and r.delta > 0: return 1
    return 0
chg["viol"] = chg.apply(violates, axis=1)
per_cf = chg.groupby(["query_i", "cf_k"]).agg(viol=("viol", "sum"), feats=("feature", lambda s: set(s))).reset_index()
def roles(S): return {TIER[f] for f in S}
per_cf["fully_unact"] = per_cf.feats.apply(lambda S: ("indicator" in roles(S)) and not ({"lever", "treatable"} & roles(S)))
per_cf["no_action"] = per_cf.feats.apply(lambda S: not ({"lever", "treatable"} & roles(S)))
per_cf["ustun_infeasible_tier"] = per_cf.feats.apply(lambda S: bool(roles(S) - {"lever", "treatable"}))
res = {
  "n_cf_with_changes": int(len(per_cf)),
  "carla_violation_cf": int((per_cf.viol > 0).sum()),
  "fully_unactionable": int(per_cf.fully_unact.sum()),
  "fully_unactionable_flagged_by_carla": int((per_cf.fully_unact & (per_cf.viol > 0)).sum()),
  "ustun_infeasible_audited_actionset": int((per_cf.viol > 0).sum()),
  "ustun_infeasible_tier_actionset": int(per_cf.ustun_infeasible_tier.sum()),
  "obs_indicator_share_changes": float((chg.feature.map(TIER) == "indicator").mean()),
}

# ---- 2. reliance: retrain published model, mean |SHAP| on the 200-patient cohort
cfg = yaml.safe_load(open(REPO / "configs/default.yaml"))
seed_everything(cfg["random"]["seed"])
X, y = load_dataset(REPO / cfg["paths"]["data_csv"])
Xtr, Xte, ytr, yte = get_train_test_split(X, y, test_size=cfg["split"]["test_size"], seed=cfg["random"]["seed"], stratify=cfg["split"]["stratify"])
r = train_xgb(Xtr, ytr, Xte, yte, XGBConfig(**cfg["xgboost"]))
res["auc"] = float(r["auc"])
q = Xte.iloc[np.argsort(r["proba"])[-200:]]
booster = r["model"].get_booster() if hasattr(r["model"], "get_booster") else r["model"]
contrib = booster.predict(xgb.DMatrix(q), pred_contribs=True)[:, :-1]
rel = pd.Series(np.abs(contrib).mean(0), index=q.columns)
mutable = [f for f in q.columns if DIRECTION.get(f) != "immutable"]
w = rel[mutable] / rel[mutable].sum()
res["reliance_weights"] = {k: round(float(v), 4) for k, v in w.sort_values(ascending=False).items()}

# ---- 3. nulls: each CF keeps its n_changes, features drawn without replacement
rng = np.random.default_rng(20261202)
ks = per_cf.feats.apply(len).values
feats = np.array(mutable)
def sim(p, B=2000):
    ind_share, fu = np.empty(B), np.empty(B)
    tier = np.array([TIER[f] for f in feats])
    for b in range(B):
        n_ind = n_tot = n_fu = 0
        for k in ks:
            s = rng.choice(len(feats), size=k, replace=False, p=p)
            t = set(tier[s]); n_ind += (tier[s] == "indicator").sum(); n_tot += k
            n_fu += ("indicator" in t) and not ({"lever", "treatable"} & t)
        ind_share[b], fu[b] = n_ind / n_tot, n_fu
    return ind_share, fu
for name, p in [("uniform", np.ones(len(feats)) / len(feats)), ("reliance", w.values)]:
    s, f = sim(p)
    res[f"null_{name}"] = {
      "indicator_share_mean": float(s.mean()), "indicator_share_95": [float(np.quantile(s, .025)), float(np.quantile(s, .975))],
      "p_indicator_share_ge_obs": float((s >= res["obs_indicator_share_changes"]).mean()),
      "fully_unact_mean": float(f.mean()), "fully_unact_95": [float(np.quantile(f, .025)), float(np.quantile(f, .975))],
      "p_fully_unact_ge_obs": float((f >= res["fully_unactionable"]).mean())}
json.dump(res, open(OUT / "carla_null_results.json", "w"), indent=2)
print(json.dumps(res, indent=2))
