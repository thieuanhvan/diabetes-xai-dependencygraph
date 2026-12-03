# Role-and-route audit: code and data for the journal version

This folder has the code, results and coding records for the journal version of the role-and-route audit ("Mutable Is Not Actionable: A Role-and-Route Audit for Counterfactual Explanations"). The role table and the route graph are in `src/depgraph/` at the root of this repository.

## Study 1: counterfactuals from the reproduced pipeline

| Folder / file | What it is | Produced by |
|---|---|---|
| `backends/run_backends.py` | Generates 1,000 DiCE counterfactuals with a given search method (`genetic`, `kdtree`) on the reproduced pipeline | `python run_backends.py genetic` |
| `backends/raw_cf_*_*.csv` | Raw counterfactuals (changed features and query indices) for each method | `run_backends.py` |
| `backends/log_*.txt` | Run logs | `run_backends.py` |
| `backends/analyze_backends.py`, output `backends_results.json` | Audit counts per method (Section IV-D) | `python analyze_backends.py` |
| `backends/sensitivity.py`, output `sensitivity_results.json` | Four readings of the route graph (Table IV) | `python sensitivity.py` |
| `carla_null/carla_null.py`, output `carla_null_results.json` | Random-selection baselines (uniform and reliance-weighted) and reliance weights | `python carla_null.py` |

`run_backends.py` and `carla_null.py` need the original pipeline ([diabetes-xai-counterfactual](https://github.com/thieuanhvan/diabetes-xai-counterfactual)) and its data. By default they look for it in a sibling folder `../diabetes-xai-counterfactual`; set `CF_REPO` to point elsewhere. The two analysis scripts need only the files in this folder and `src/`.

The published random-search configuration, the seed sweep and the enforcement experiment (Tables III and V) are produced by the scripts at the root of the repository (`run_*.py`, results in `outputs/`).

Route-constrained regeneration (Section IV-E) is `run_route_enforce.py` at the root, results in `outputs/route_enforcement.csv`. Its rows labelled `baseline_published` are that script's own unconstrained run, which does not replay the discarded first pass of the published pipeline; they match `outputs/seed_sweep.csv` (used for Table V) only at seed 42. Only aggregate results are saved for these runs, not the raw counterfactuals.

## Study 1: further scripts

| File | What it is |
|---|---|
| `study1_extra/validity_by_change_type.py` | Validity of counterfactuals that move an indicator but no lever versus those that move a lever (Section VI) |
| `study1_extra/audit_by_label.py`, `query_labels.csv` | Audit split by the queries' survey label (Section IV-A) |
| `study1_extra/sensitivity_extra.py` | Cap on the size of the weight change and diagnoses as indicators (Section IV-D) |
| `study1_extra/unsupported_baseline.py`, output `unsupported_baseline_results.json` | Chance baseline for the unsupported share, uniform and reliance-weighted draws (Section IV-D) |
| `study1_extra/cost_barrier_and_marginal.py`, output `cost_barrier_and_marginal_results.json` | Cost barrier to care recoded as an access factor; chance baseline that keeps each generator's feature-change frequencies (Sections IV-D, VI) |
| `study1_extra/ci_study1.py` | 95% CIs for the Study 1 unsupported shares, bootstrap over people (Table IV) |

## Section IV-F: two diagnostic datasets

| Folder / file | What it is |
|---|---|
| `external_data/uci_heart/`, `external_data/uci_ckd/` | UCI Heart Disease (Cleveland) and UCI Chronic Kidney Disease data, redistributed under CC BY 4.0 (doi:10.24432/C52P4X, doi:10.24432/C5G020) |
| `external_data/route_edges_heart_ckd_20261203.md`, `.json` | Roles and guideline-sourced edges for both datasets, with grades, sources and quotations |
| `multi/run_multi.py` | Trains XGBoost and generates counterfactuals with DiCE random, DiCE genetic and a nearest-instance generator: `python run_multi.py <heart\|ckd> <declared\|indicators_locked> <seed> [genetic_timeout_s]` |
| `multi/analyze_multi.py`, output `multi_results.json` | Audit, random-selection baseline, role sensitivity, patient-clustered bootstrap and the exhaustive existence check over treatable features (Table VI) |
| `multi/existence_extra.py`, output `existence_extra_results.json` | Existence check restricted to decreases, and the indicator share among random-search counterfactuals for queries that can flip (Section IV-F) |
| `multi/out/` | Raw counterfactuals (one row per change and one per counterfactual) and run metadata |

Table VI uses only the declared runs (seeds 42, 123, 2024, 7, 31337) and the existence check. The `indicators_locked` runs are descriptive; DiCE genetic search was given a 60 s limit per person there, and the timed-out people are listed in the metadata. These runs lock the features coded as indicators in `multi/roles_multi.json`, which codes the kidney diagnoses as treatable; the audit in `analyze_multi.py` codes them as indicators (Section IV-F).

## Study 2: documented cases in published papers

| File | What it is |
|---|---|
| `study2/protocol_study2_en_v1_20261202.md` | Protocol, frozen before coding |
| `study2/protocol_study2_amendment1_en_20261202.md` | Amendment 1 |
| `study2/search/search.py`, `search2.py` | Database searches and forward citation searches. One citation seed is a coded record and is replaced by `WITHHELD_SEED_DOI` |
| `study2/records.json` | Record IDs (S01–S53) and whether a full text was available |
| `study2/coding/coderA_*`, `coderB_*`, `coderC_*` | Independent codings by the three LLM coders |
| `study2/coding/batch*.json` | Coding batches |
| `study2/coding/disagreements.json`, `adjudication.json` | Disagreements and their adjudication |
| `study2/coding/final_codes.csv`, `amendment1_final.json` | Final codes |
| `study2/coding/prompts_llm_agents.md` | Prompts given to the coders |
| `study2/coding/amendment1_adjudication_log_20261203.json`, `amendment1_final_adjudicated_20261203.json` | Logged reconciliation of the amendment codes with the first-round adjudication (one recode, S10) |
| `study2/kappa_outcome23.py` | Agreement on the first-round outcome variable (23 papers) |
| `study2/agreement.py`, `summarize.py` | Agreement statistics and summary counts |
| `study2/online_resources/` | Online Resources 2 (the 10 cases, with verbatim evidence) and 3 (papers not counted) |

`summarize.py` reads a manifest with DOIs and titles that is not released; the released `records.json` keeps only record numbers.

Papers are identified by record numbers only. DOIs, titles and file names have been removed from these files. The key from record numbers to DOIs is given to the editor and reviewers. Full texts are not redistributed.

## Licence

As for the rest of the repository (see `LICENSE`).
