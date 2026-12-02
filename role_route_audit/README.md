# Role-and-route audit: code and data for the journal version

This folder has the code, results and coding records for the journal version of the role-and-route audit ("Mutable Is Not Actionable: A Role-and-Route Audit for Counterfactual Explanations"). The role table and the route graph are in `src/depgraph/` at the root of this repository.

## Study 1: counterfactuals from the reproduced pipeline

| Folder / file | What it is | Produced by |
|---|---|---|
| `backends/run_backends.py` | Generates 1,000 DiCE counterfactuals with a given search method (`genetic`, `kdtree`) on the reproduced pipeline | `python run_backends.py genetic` |
| `backends/raw_cf_*_*.csv` | Raw counterfactuals (changed features and query indices) for each method | `run_backends.py` |
| `backends/log_*.txt` | Run logs | `run_backends.py` |
| `backends/analyze_backends.py`, output `backends_results.json` | Audit counts per method (Section 4.5) | `python analyze_backends.py` |
| `backends/sensitivity.py`, output `sensitivity_results.json` | Four readings of the route graph (Table 4) | `python sensitivity.py` |
| `carla_null/carla_null.py`, output `carla_null_results.json` | Random-selection baselines (uniform and reliance-weighted) and reliance weights | `python carla_null.py` |

`run_backends.py` and `carla_null.py` need the original pipeline ([diabetes-xai-counterfactual](https://github.com/thieuanhvan/diabetes-xai-counterfactual)) and its data. By default they look for it in a sibling folder `../diabetes-xai-counterfactual`; set `CF_REPO` to point elsewhere. The two analysis scripts need only the files in this folder and `src/`.

The published random-search configuration, the seed sweep and the enforcement experiment (Tables 2, 3 and 5) are produced by the scripts at the root of the repository (`run_*.py`, results in `outputs/`).

Route-constrained regeneration (Section 4.6) is `run_route_enforce.py` at the root, results in `outputs/route_enforcement.csv`. Its rows labelled `baseline_published` are that script's own unconstrained run, which does not replay the discarded first pass of the published pipeline; they match `outputs/seed_sweep.csv` (used for Table 5) only at seed 42.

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
| `study2/agreement.py`, `summarize.py` | Agreement statistics and summary counts |
| `study2/online_resources/` | Online Resources 2 (the 11 cases, with verbatim evidence) and 3 (papers not counted) |

`summarize.py` reads a manifest with DOIs and titles that is not released; the released `records.json` keeps only record numbers.

Papers are identified by record numbers only. DOIs, titles and file names have been removed from these files. The key from record numbers to DOIs is given to the editor and reviewers. Full texts are not redistributed.

## Licence

As for the rest of the repository (see `LICENSE`).
