"""Two figures in Section IV-F not written by analyze_multi.py (added 03/12/2026).
1. Existence check restricted to decreases: treatable features may only take observed values at or
   below the person's own value (direction of treatment).
2. For heart queries that do have a treatable-only flip, the share of valid DiCE random-search
   counterfactuals that move an indicator.
Run: python existence_extra.py   (needs the declared runs in out/ and the UCI data)."""
import itertools, json, sys
import numpy as np, pandas as pd
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
H = Path(__file__).parent; sys.path.insert(0, str(H))
from analyze_multi import queries, roles_for, SEEDS

def flips(ds, seed, decrease_only):
    q, m, d, feats = queries(ds, seed)
    R, _, _ = roles_for(ds, "main")
    tf = [f for f in feats if R[f] == "treatable"]
    vals = [np.sort(d[f].unique()) for f in tf]
    grid = pd.DataFrame(list(itertools.product(*vals)), columns=tf)
    out = {}
    for qi, (_, x) in enumerate(q.iterrows()):
        g = grid[(grid <= x[tf].values).all(axis=1)] if decrease_only else grid
        X = pd.DataFrame(np.repeat(x.values[None, :], len(g), 0), columns=feats)
        for f in tf: X[f] = g[f].values
        out[qi] = bool(len(X)) and bool((m.predict(X[feats]) == 0).any())
    return out, R

res = {}
for ds in ("heart", "ckd"):
    none_all = none_dec = n = 0; ind_moves = []
    for s in SEEDS:
        fa, R = flips(ds, s, False); fd, _ = flips(ds, s, True)
        n += len(fa); none_all += sum(not v for v in fa.values()); none_dec += sum(not v for v in fd.values())
        stem = H / "out" / f"{ds}_declared_{s}_random"
        c, ix = pd.read_csv(f"{stem}.csv"), pd.read_csv(f"{stem}_index.csv")
        S = c.groupby(["query_i", "cf_k"]).feature.apply(set).to_dict()
        for _, x in ix[ix.valid == 1].iterrows():
            if fa.get(x.query_i):
                ind_moves.append(any(R[f] == "indicator" for f in S.get((x.query_i, x.cf_k), set())))
    res[ds] = dict(n_query=n, no_flip_any=none_all, no_flip_decrease_only=none_dec,
                   queries_with_flip=n - none_all, random_cf_on_flip_queries=len(ind_moves),
                   share_moving_indicator=float(np.mean(ind_moves)) if ind_moves else None)
json.dump(res, open(H / "existence_extra_results.json", "w"), indent=1)
print(json.dumps(res, indent=1))
