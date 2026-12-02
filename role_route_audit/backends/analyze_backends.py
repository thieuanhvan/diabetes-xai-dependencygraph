"""Audit, CARLA-style count and random-selection nulls for each DiCE backend (02/12/2026)."""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
DG = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(DG / "src"))
from depgraph.nodes import DIRECTION, TIER
from depgraph.audit import classify
H = Path(__file__).parent
W = json.load(open(H.parent / "carla_null/carla_null_results.json"))["reliance_weights"]
src = {"random": (DG / "outputs/raw_cf_changes.csv", DG / "outputs/raw_cf_index.csv")}
for m in ("kdtree", "genetic"):
    if (H / f"raw_cf_index_{m}.csv").exists() and (H / f"raw_cf_index_{m}.csv").stat().st_size > 5: src[m] = (H / f"raw_cf_changes_{m}.csv", H / f"raw_cf_index_{m}.csv")
def viol(f, d):
    t = DIRECTION[f]; return t == "immutable" or (t == "monotonic_up" and d < 0) or (t == "monotonic_down" and d > 0)
out = {}
for m, (cp, ip) in src.items():
    c, i = pd.read_csv(cp), pd.read_csv(ip)
    c["v"] = [viol(f, d) for f, d in zip(c.feature, c.delta)]
    g = c.groupby(["query_i", "cf_k"]).agg(S=("feature", set), v=("v", "sum")).reset_index()
    d = i.merge(g, on=["query_i", "cf_k"], how="left")
    d["S"] = d.S.apply(lambda s: s if isinstance(s, set) else set()); d["v"] = d.v.fillna(0)
    r = [classify(s) for s in d.S]; d["fu"] = [x["fully_unactionable"] for x in r]; d["un"] = [x["unsupported"] for x in r]
    dv = d[d.valid == 1]
    res = dict(n_cf=len(d), n_patients=int(d.query_i.nunique()), validity=round(d.valid.mean(), 4), n_changes=len(c),
               changes_by_role=c.feature.map(TIER).value_counts().to_dict(),
               indicator_share=round((c.feature.map(TIER) == "indicator").mean(), 4),
               unsupported=int(d.un.sum()), fully_unactionable=int(d.fu.sum()), fully_unactionable_share=round(d.fu.mean(), 4),
               valid_n=len(dv), valid_unsupported=int(dv.un.sum()), valid_fully_unactionable=int(dv.fu.sum()),
               carla_flagged=int((d.v > 0).sum()), carla_flagged_of_fully_unact=int(((d.v > 0) & d.fu).sum()),
               top_features=c.feature.value_counts().head(8).to_dict())
    ks = d.S.apply(len); ks = ks[ks > 0].values
    rng = np.random.default_rng(20261202)
    for lab, feats in [("uniform17", [f for f in DIRECTION if DIRECTION[f] != "immutable"]),
                       ("uniform16_noDiffWalk", [f for f in DIRECTION if DIRECTION[f] != "immutable" and f != "DiffWalk"]),
                       ("reliance", list(W))]:
        p = np.array([W[f] for f in feats]) if lab == "reliance" else np.ones(len(feats))
        p = p / p.sum(); tier = np.array([TIER[f] for f in feats]); sh = []
        for b in range(1000):
            ni = nt = 0
            for k in ks:
                s = rng.choice(len(feats), size=min(k, len(feats)), replace=False, p=p); ni += (tier[s] == "indicator").sum(); nt += len(s)
            sh.append(ni / nt)
        sh = np.array(sh); res[f"null_{lab}_indicator_share"] = [round(sh.mean(), 4), round(np.quantile(sh, .025), 4), round(np.quantile(sh, .975), 4)]
    out[m] = res
json.dump(out, open(H / "backends_results.json", "w"), indent=1, default=int)
print(json.dumps(out, indent=1, default=int))
