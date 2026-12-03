"""Validity of counterfactuals that move an indicator but no lever, versus those that move a lever
(published random-search configuration, seed 42; Section VI). Reads outputs/raw_cf_*.csv."""
from pathlib import Path
import pandas as pd
R = Path(__file__).resolve().parents[2] / "outputs"
LEVERS = {"BMI", "PhysActivity", "Fruits", "Veggies", "Smoker", "HvyAlcoholConsump", "NoDocbcCost"}
INDICATORS = {"GenHlth", "PhysHlth", "MentHlth", "DiffWalk"}
c, ix = pd.read_csv(R / "raw_cf_changes.csv"), pd.read_csv(R / "raw_cf_index.csv")
S = c.groupby(["query_i", "cf_k"]).feature.apply(set)
ix["S"] = [S.get((q, k), set()) for q, k in zip(ix.query_i, ix.cf_k)]
ind_no_lever = ix[ix.S.apply(lambda s: bool(s & INDICATORS) and not (s & LEVERS))]
lever = ix[ix.S.apply(lambda s: bool(s & LEVERS))]
print(f"indicator, no lever: validity {ind_no_lever.valid.mean():.4f}, n = {len(ind_no_lever)}")
print(f"any lever:           validity {lever.valid.mean():.4f}, n = {len(lever)}")
