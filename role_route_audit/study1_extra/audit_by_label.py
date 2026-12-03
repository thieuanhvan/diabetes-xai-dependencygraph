"""Study 1 audit split by the queries' survey label (Section IV-B). The label is self-reported
diabetes or prediabetes, so queries with label 1 already report the condition. Labels come from
query_labels.csv (recovered by matching each query's predicted probability to the retrained
pipeline's test set; see the original pipeline repository). Reported graph: lever sources only."""
from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; R = H.parents[1]
EDGES = {("BMI", "GenHlth"), ("BMI", "PhysHlth"), ("PhysActivity", "GenHlth"), ("PhysActivity", "MentHlth"),
         ("PhysActivity", "PhysHlth"), ("Smoker", "PhysHlth")}
LEVERS = {"BMI", "PhysActivity", "Fruits", "Veggies", "Smoker", "HvyAlcoholConsump", "NoDocbcCost"}
IND = {"GenHlth", "PhysHlth", "MentHlth", "DiffWalk"}
lab = pd.read_csv(H / "query_labels.csv").set_index("query_i").label
for name, cf, ixf in [("random", R / "outputs/raw_cf_changes.csv", R / "outputs/raw_cf_index.csv"),
                      ("genetic", H.parent / "backends/raw_cf_changes_genetic.csv", H.parent / "backends/raw_cf_index_genetic.csv")]:
    c, ix = pd.read_csv(cf), pd.read_csv(ixf)
    S = c.groupby(["query_i", "cf_k"]).feature.apply(set)
    ix["unsup"] = [any(not any((u, v) in EDGES for u in s & LEVERS) for v in s & IND)
                   for s in (S.get((q, k), set()) for q, k in zip(ix.query_i, ix.cf_k))]
    ix["label"] = ix.query_i.map(lab)
    v = ix[ix.valid == 1]
    print(name, "all:", int(v.unsup.sum()), "/", len(v), f"{v.unsup.mean():.4f}")
    for l, g in v.groupby("label"):
        print(f"  label {l}: queries {ix[ix.label == l].query_i.nunique()}, unsupported {int(g.unsup.sum())} / {len(g)} = {g.unsup.mean():.4f}")
