"""Chance baseline for unsupported counterfactuals in Study 1 (added 03/12/2026).
Each valid counterfactual keeps its number of changed features; that many features are drawn
without replacement from the features free to vary, uniformly or in proportion to the model's
reliance (mean |SHAP|, from carla_null_results.json), 1,000 times. The draw is audited with the
reported graph (levers as route sources, any direction, i.e. favourable to finding a route).
Feature sets: the 17 declared-mutable features, and the 16 actually varied (without DiffWalk)."""
import json, sys
import numpy as np, pandas as pd
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "src"))
from depgraph.edges import EDGES
from depgraph.nodes import TIER
I = {f for f, t in TIER.items() if t == "indicator"}; E = {(e.src, e.dst) for e in EDGES}
def unsup(s): return any(not any((u, v) in E for u in s if TIER[u] == "lever") for v in s & I)
W = json.load(open(R / "role_route_audit/carla_null/carla_null_results.json"))["reliance_weights"]
runs = {"random": ("outputs/raw_cf_changes.csv", "outputs/raw_cf_index.csv"),
        "genetic": ("role_route_audit/backends/raw_cf_changes_genetic.csv", "role_route_audit/backends/raw_cf_index_genetic.csv")}
rng = np.random.default_rng(20261203); B = 1000; res = {}
for m, (cp, ip) in runs.items():
    c, ix = pd.read_csv(R / cp), pd.read_csv(R / ip)
    G = c.groupby(["query_i", "cf_k"]).feature.apply(set).to_dict()
    S = [G.get(k, set()) for k in zip(ix.query_i, ix.cf_k)]
    v = [s for s, ok in zip(S, ix.valid) if ok == 1]
    ks = np.array([len(s) for s in v]); obs = float(np.mean([unsup(s) for s in v]))
    res[m] = {"n_valid": len(v), "observed": obs}
    for setname, feats in [("declared17", list(W)), ("varied16", [f for f in W if f != "DiffWalk"])]:
        for pname in ("uniform", "reliance"):
            p = np.ones(len(feats)) if pname == "uniform" else np.array([W[f] for f in feats])
            p = p / p.sum(); F = np.array(feats); sims = np.empty(B)
            for b in range(B):
                sims[b] = np.mean([unsup(set(F[rng.choice(len(F), k, replace=False, p=p)])) if k else False for k in ks])
            res[m][f"{setname}_{pname}"] = {"mean": float(sims.mean()), "q025": float(np.quantile(sims, .025)), "q975": float(np.quantile(sims, .975))}
json.dump(res, open(Path(__file__).parent / "unsupported_baseline_results.json", "w"), indent=1)
print(json.dumps(res, indent=1))
