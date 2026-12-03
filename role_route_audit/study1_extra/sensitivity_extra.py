"""Two further readings of the Study 1 audit (round-8 review), seed 42, both generators.
(1) Size of the weight change: body mass index counts as a route source only if the relative
    reduction is at most a cap (15% or 25%); guideline text behind the BMI edges cites 5-7% loss.
(2) Diagnoses: high blood pressure and high cholesterol ("ever told") switched off count as
    indicator changes, as the kidney diagnoses do in Section IV-F; edges into them from levers
    (outputs/edges_full.csv) can support them.
Reported graph: lever sources only."""
from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; R = H.parents[1]
E = pd.read_csv(R / "outputs/edges_full.csv")
LEVERS = {"BMI", "PhysActivity", "Fruits", "Veggies", "Smoker", "HvyAlcoholConsump", "NoDocbcCost"}
IND0 = {"GenHlth", "PhysHlth", "MentHlth", "DiffWalk"}
IND1 = IND0 | {"HighBP", "HighChol"}
EDGES = {(u, v) for u, v in zip(E.source, E.target) if u in LEVERS}

def unsup(ch, ind, cap):
    d = dict(zip(ch.feature, zip(ch.x_before, ch.x_after)))
    src = set()
    for f in set(d) & LEVERS:
        if f == "BMI" and cap is not None:
            b, a = d[f]
            if a >= b or (b - a) / b > cap: continue
        src.add(f)
    return any(not any((u, v) in EDGES for u in src) for v in set(d) & ind)

out = {}
for name, cf, ixf in [("random", R / "outputs/raw_cf_changes.csv", R / "outputs/raw_cf_index.csv"),
                      ("genetic", H.parent / "backends/raw_cf_changes_genetic.csv", H.parent / "backends/raw_cf_index_genetic.csv")]:
    c, ix = pd.read_csv(cf), pd.read_csv(ixf)
    G = {k: g for k, g in c.groupby(["query_i", "cf_k"])}
    v = ix[ix.valid == 1]
    empty = c.iloc[0:0]
    bmi = c[c.feature == "BMI"]; rel = (bmi.x_before - bmi.x_after) / bmi.x_before
    print(name, f"BMI reductions: median {rel.median():.3f}, share <= 15% {(rel <= .15).mean():.3f}, <= 25% {(rel <= .25).mean():.3f}")
    for lab, ind, cap in [("reported", IND0, None), ("BMI cap 25%", IND0, .25), ("BMI cap 15%", IND0, .15),
                          ("diagnoses as indicators", IND1, None), ("both, cap 25%", IND1, .25), ("both, cap 15%", IND1, .15)]:
        n = sum(unsup(G.get((q, k), empty), ind, cap) for q, k in zip(v.query_i, v.cf_k))
        out[(name, lab)] = (n, len(v)); print(f"  {lab:26s} {n:4d} / {len(v)} = {n / len(v):.4f}")
