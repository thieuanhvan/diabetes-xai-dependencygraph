"""Two checks added 03/12/2026 after an external review.
1. Cost barrier to care (NoDocbcCost) coded as a non-actionable access proxy (immutable) instead
   of a lever: effect on unsupported, fully unactionable and role-only counts (valid CFs, seed 42).
2. Chance baseline for unsupported CFs that preserves each generator's empirical feature-change
   frequencies (features drawn in proportion to how often the generator changes them), keeping
   each CF's number of changes, 1,000 draws, reported graph."""
import json, sys
import numpy as np, pandas as pd
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "src"))
from depgraph.edges import EDGES
from depgraph.nodes import TIER
E = {(e.src, e.dst) for e in EDGES}
def audit(s, T):
    I = {f for f in s if T[f] == "indicator"}; L = {f for f in s if T[f] == "lever"}; LT = {f for f in s if T[f] in ("lever", "treatable")}
    return (any(not any((u, v) in E for u in L) for v in I), bool(I) and not LT, bool(I) and not L)
T2 = dict(TIER); T2["NoDocbcCost"] = "immutable"
runs = {"random": ("outputs/raw_cf_changes.csv", "outputs/raw_cf_index.csv"),
        "genetic": ("role_route_audit/backends/raw_cf_changes_genetic.csv", "role_route_audit/backends/raw_cf_index_genetic.csv")}
rng = np.random.default_rng(20261203); res = {}
for m, (cp, ip) in runs.items():
    c, ix = pd.read_csv(R / cp), pd.read_csv(R / ip)
    G = c.groupby(["query_i", "cf_k"]).feature.apply(set).to_dict()
    S = [G.get(k, set()) for k in zip(ix.query_i, ix.cf_k)]
    v = [s for s, ok in zip(S, ix.valid) if ok == 1]
    a1 = np.array([audit(s, TIER) for s in v]); a2 = np.array([audit(s, T2) for s in v])
    res[m] = {"n_valid": len(v), "lever": dict(zip(["unsup", "fully", "role_only"], a1.sum(0).tolist())),
              "cost_as_immutable": dict(zip(["unsup", "fully", "role_only"], a2.sum(0).tolist())),
              "cfs_changing_cost": int(sum("NoDocbcCost" in s for s in v))}
    freq = c.feature.value_counts(); F = np.array(freq.index); p = (freq / freq.sum()).values
    ks = np.array([len(s) for s in v]); sims = np.empty(1000)
    for b in range(1000):
        sims[b] = np.mean([audit(set(F[rng.choice(len(F), min(k, len(F)), replace=False, p=p)]), TIER)[0] if k else False for k in ks])
    res[m]["marginal_baseline"] = {"observed": float(a1[:, 0].mean()), "mean": float(sims.mean()),
                                   "q025": float(np.quantile(sims, .025)), "q975": float(np.quantile(sims, .975))}
json.dump(res, open(Path(__file__).parent / "cost_barrier_and_marginal_results.json", "w"), indent=1)
print(json.dumps(res, indent=1))
