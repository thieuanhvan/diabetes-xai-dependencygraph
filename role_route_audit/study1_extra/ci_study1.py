"""95% CIs for the Study 1 unsupported shares (reported graph, seed 42), bootstrap over people
(query records), 4000 resamples. Added 03/12/2026."""
import sys
import numpy as np, pandas as pd
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "src"))
from depgraph.edges import EDGES
from depgraph.nodes import TIER
I = {f for f, t in TIER.items() if t == "indicator"}; E = {(e.src, e.dst) for e in EDGES}
runs = {"random": ("outputs/raw_cf_changes.csv", "outputs/raw_cf_index.csv"),
        "genetic": ("role_route_audit/backends/raw_cf_changes_genetic.csv", "role_route_audit/backends/raw_cf_index_genetic.csv")}
for m, (cp, ip) in runs.items():
    c, ix = pd.read_csv(R / cp), pd.read_csv(R / ip)
    G = c.groupby(["query_i", "cf_k"]).feature.apply(set).to_dict()
    S = [G.get(k, set()) for k in zip(ix.query_i, ix.cf_k)]
    ix["un"] = [any(not any((u, v) in E for u in s if TIER[u] == "lever") for v in s & I) for s in S]
    v = ix[ix.valid == 1]; g = v.groupby("query_i").un.agg(["sum", "count"]); a, b = g["sum"].values, g["count"].values
    rng = np.random.default_rng(0)
    bs = [a[i].sum() / b[i].sum() for i in (rng.integers(0, len(a), len(a)) for _ in range(4000))]
    lo, hi = np.quantile(bs, [.025, .975])
    print(f"{m}: {int(v.un.sum())}/{len(v)} = {v.un.mean():.4f}, 95% CI {lo:.4f}-{hi:.4f}")

# Added 03/12/2026: the same for the 60 queries whose survey label is 0 (no self-reported diabetes
# or prediabetes); counts are over valid counterfactuals, CI from a bootstrap over these people.
lab = pd.read_csv(Path(__file__).parent / "query_labels.csv").set_index("query_i").label
for m, (cp, ip) in runs.items():
    c, ix = pd.read_csv(R / cp), pd.read_csv(R / ip)
    G = c.groupby(["query_i", "cf_k"]).feature.apply(set).to_dict()
    S = [G.get(k, set()) for k in zip(ix.query_i, ix.cf_k)]
    ix["un"] = [any(not any((u, v) in E for u in s if TIER[u] == "lever") for v in s & I) for s in S]
    v = ix[(ix.valid == 1) & (ix.query_i.map(lab) == 0)]
    g = v.groupby("query_i").un.agg(["sum", "count"]); a, b = g["sum"].values, g["count"].values
    rng = np.random.default_rng(0)
    bs = [a[i].sum() / b[i].sum() for i in (rng.integers(0, len(a), len(a)) for _ in range(4000))]
    lo, hi = np.quantile(bs, [.025, .975])
    print(f"{m}, label 0: {int(v.un.sum())}/{len(v)} = {v.un.mean():.4f}, people {len(g)}, 95% CI {lo:.4f}-{hi:.4f}")
