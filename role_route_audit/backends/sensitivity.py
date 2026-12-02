"""P7 revision 2 (02/12/2026): edge/rule sensitivity of the unsupported rate and nulls on matched supports."""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
DG = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(DG / "src"))
from depgraph.nodes import DIRECTION, TIER
from depgraph.edges import EDGES
H = Path(__file__).parent
W = json.load(open(H.parent / "carla_null/carla_null_results.json"))["reliance_weights"]
IND = {f for f in TIER if TIER[f] == "indicator"}
def sources(v, treat, extra):
    ok = {"lever", "treatable"} if treat else {"lever"}
    s = {e.src for e in EDGES if e.dst == v and TIER.get(e.src) in ok}
    return s | (extra.get(v, set()))
def load(m):
    cp, ip = ((DG / "outputs/raw_cf_changes.csv", DG / "outputs/raw_cf_index.csv") if m == "random"
              else (H / f"raw_cf_changes_{m}.csv", H / f"raw_cf_index_{m}.csv"))
    c, i = pd.read_csv(cp), pd.read_csv(ip)
    g = c.groupby(["query_i", "cf_k"]).feature.apply(set).reset_index()
    d = i.merge(g, on=["query_i", "cf_k"], how="left"); d["feature"] = d.feature.apply(lambda s: s if isinstance(s, set) else set())
    return c, d
out = {"sensitivity": {}, "nulls": {}}
SCEN = {"graph, lever sources (reported)": (False, {}), "+ BMI to MentHlth": (False, {"MentHlth": {"BMI"}}),
        "treatable sources count": (True, {}), "treatable sources + BMI to MentHlth": (True, {"MentHlth": {"BMI"}})}
for m in ("random", "genetic"):
    c, d = load(m); dv = d[d.valid == 1]; out["sensitivity"][m] = {"n_valid": len(dv)}
    for lab, (tr, ex) in SCEN.items():
        n = sum(any(not (sources(v, tr, ex) & S) for v in S & IND) for S in dv.feature)
        out["sensitivity"][m][lab] = [int(n), round(100 * n / len(dv), 4)]
    # nulls on matched supports
    ks = d.feature.apply(len); ks = ks[ks > 0].values
    obs_share = float((c.feature.map(TIER) == "indicator").mean()); obs_fu = int(sum(("indicator" in {TIER[f] for f in S}) and not ({"lever", "treatable"} & {TIER[f] for f in S}) for S in d.feature))
    res = {"observed_indicator_share": round(100 * obs_share, 4), "observed_fully_unactionable": obs_fu}
    for sup_lab, feats in [("17 declared mutable", [f for f in DIRECTION if DIRECTION[f] != "immutable"]),
                           ("16 actually varied", [f for f in DIRECTION if DIRECTION[f] != "immutable" and f != "DiffWalk"])]:
        for wl in ("uniform", "reliance"):
            p = np.array([W[f] for f in feats]) if wl == "reliance" else np.ones(len(feats)); p = p / p.sum()
            tier = np.array([TIER[f] for f in feats]); rng = np.random.default_rng(20261202); sh, fu = [], []
            for b in range(1000):
                ni = nt = nf = 0
                for k in ks:
                    s = rng.choice(len(feats), size=min(k, len(feats)), replace=False, p=p); t = set(tier[s])
                    ni += (tier[s] == "indicator").sum(); nt += len(s); nf += ("indicator" in t) and not ({"lever", "treatable"} & t)
                sh.append(ni / nt); fu.append(nf)
            sh, fu = np.array(sh), np.array(fu)
            res[f"{wl}, {sup_lab}"] = {"indicator_share": [round(100 * sh.mean(), 4), round(100 * np.quantile(sh, .025), 4), round(100 * np.quantile(sh, .975), 4)],
                                        "fully_unactionable": [round(fu.mean(), 2), int(np.quantile(fu, .025)), int(np.quantile(fu, .975))]}
    out["nulls"][m] = res
json.dump(out, open(H / "sensitivity_results.json", "w"), indent=1)
print(json.dumps(out, indent=1))
