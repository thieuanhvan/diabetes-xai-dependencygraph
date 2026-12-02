"""P7 revision (02/12/2026): rerun the published DiCE pipeline with the genetic and kdtree
backends (same model, cohort, features_to_vary, permitted ranges) and dump raw CF changes,
so Study 1 can be compared across generators. Usage: python run_backends.py genetic|kdtree"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd, yaml
DG = Path(__file__).resolve().parents[2]; REPO = Path(os.environ.get("CF_REPO", "../diabetes-xai-counterfactual")).resolve()
sys.path.insert(0, str(REPO)); os.chdir(REPO)
from src.pipelines.counterfactual.dice_runner import DiCEConfig, DiCERunner
from src.pipelines.counterfactual.feature_taxonomy import get_discrete_features
from src.pipelines.data.loader import TARGET_COL, load_dataset
from src.pipelines.models.xgb_train import XGBConfig, train_xgb
from src.pipelines.preprocessing.pipeline import get_train_test_split
from src.utils.seed import seed_everything
method = sys.argv[1]; OUT = Path(__file__).parent
cfg = yaml.safe_load(open(REPO / "configs/default.yaml")); seed_everything(cfg["random"]["seed"])
X, y = load_dataset(REPO / cfg["paths"]["data_csv"])
Xtr, Xte, ytr, yte = get_train_test_split(X, y, test_size=cfg["split"]["test_size"], seed=cfg["random"]["seed"], stratify=cfg["split"]["stratify"])
res = train_xgb(Xtr, ytr, Xte, yte, XGBConfig(**cfg["xgboost"])); print("AUC", round(res["auc"], 4))
hi = np.argsort(res["proba"])[-200:]; Q = Xte.iloc[hi].reset_index(drop=True)
d = cfg["dice"]
run = DiCERunner(model=res["model"], X_train=Xtr, y_train=ytr, target_col=TARGET_COL,
                 config=DiCEConfig(method=method, n_counterfactuals=d["n_counterfactuals"], desired_class=d["desired_class"],
                                   proximity_weight=d["proximity_weight"], diversity_weight=d["diversity_weight"], per_query=True))
cfx = run.generate(Q); disc = set(get_discrete_features()); C, I = [], []
for i in range(len(Q)):
    o = cfx[i]; cfs = o.final_cfs_df if o is not None else None
    if cfs is None or len(cfs) == 0: continue
    cfs = cfs.drop(columns=[TARGET_COL], errors="ignore").copy()
    for c in disc:
        if c in cfs.columns: cfs[c] = cfs[c].round().astype(int)
    cfs = cfs[Q.columns]; pr = res["model"].predict(cfs.values)
    for k in range(len(cfs)):
        n = 0
        for f in Q.columns:
            b, a = float(Q.iloc[i][f]), float(cfs.iloc[k][f])
            ch = int(round(b)) != int(round(a)) if f in disc else abs(a - b) > 1e-6
            if ch: n += 1; C.append(dict(query_i=i, cf_k=k, feature=f, x_before=b, x_after=a, delta=a - b))
        I.append(dict(query_i=i, cf_k=k, cf_pred=int(pr[k]), valid=int(pr[k] == d["desired_class"]), n_changes=n))
pd.DataFrame(C).to_csv(OUT / f"raw_cf_changes_{method}.csv", index=False)
pd.DataFrame(I).to_csv(OUT / f"raw_cf_index_{method}.csv", index=False)
print(method, "CFs", len(I), "changes", len(C))
