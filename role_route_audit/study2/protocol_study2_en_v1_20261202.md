# Study 2 coding protocol (frozen 02/12/2026 before any coding of the expanded set)

## Population
All 53 open-access records in `../candidates2.json` (82 applied clinical tabular counterfactual papers from the round-2 search, 2,898 records screened by title and abstract). Full text is read from the open version (PMC XML, publisher HTML/PDF, preprint server). A record whose full text cannot be retrieved without login, CAPTCHA or paywall is coded `no_fulltext` and kept in the denominator table.

## Unit
One paper. If a paper has several models or datasets, code the counterfactuals the paper presents most prominently (the worked example or the summary table of changed features).

## Variables (code in this order; stop when a gate fails)
1. `eligible` (yes/no): the paper generates counterfactual explanations (or recourse) for a prediction model on tabular clinical, health-survey or health-record data. No if: imaging/signal/text only, causal-effect estimation only (counterfactual outcomes, treatment effects), synthetic data only, review without own counterfactuals.
2. `intended_use`: how the paper presents its counterfactuals.
   - `advice`: as recommendations, interventions, preventive or lifestyle measures, actionable insights, "what the patient/clinician could change" (to patients or clinicians).
   - `model_inspection`: to explain or debug the model, analyse misclassifications, compare explainers, or show how predictions flip, with no claim that the changes are actions.
   - `unclear`: both readings are defensible from the text.
   Quote (≤ 25 words) the sentence that decides the code.
3. `features_printed` (yes/no): the paper prints which features its counterfactuals change (table, figure with readable labels, or text).
4. For papers with `intended_use` in {advice, unclear} and `features_printed` = yes: list every changed feature shown, and give each a role:
   - `lever`: behaviour the patient performs (activity, diet, smoking, alcohol, adherence, sleep) or body weight/BMI.
   - `treatable`: a clinical state normally changed through a clinician (blood pressure, cholesterol, glucose-lowering treatment status, medication dose).
   - `indicator`: a report or measurement of health status that is not itself an action: self-rated health, symptom severity or presence (chest pain, angina, fatigue), days of poor health, test results that define or directly measure the predicted outcome (eGFR/creatinine for kidney disease, HbA1c or fasting glucose for diabetes, ST slope or max heart rate in an exercise test for heart disease), diagnosis history.
   - `immutable`: age, sex, ethnicity, family history, past events, socioeconomic status, access to care.
   - `intervention`: a variable the clinician directly sets (surgical technique, drug choice, device setting).
   Ambiguous features: code the role and add a note; HbA1c or glucose in a diabetes-prediction model is `indicator`; blood pressure in a cardiovascular-risk model is `treatable`.
5. `outcome_targeting` (yes/no/unclear): at least one presented counterfactual changes an `indicator` (or `immutable`) feature without changing a `lever`, `treatable` or `intervention` feature that could produce it.
6. `restricts_features` (yes/no/unclear): the paper states that it restricted which features may vary (immutable list, features_to_vary, action set).
7. `reports_actionability_metric` (yes/no): the paper reports any actionability, feasibility or constraint-violation measure.

## Coders
Two independent coders read each full text with this protocol only (no access to the other coder, the manuscript or the expected result). Both are instances of the same language-model family; this is disclosed in the manuscript as a limitation, together with the agreement statistics. Disagreements are resolved by a third reading that sees both codes and the quotes, and the resolution is logged.

## Outputs
Per paper: all variables, quotes, notes. Summary: counts per gate; among `advice` papers with printed features, the share with `outcome_targeting` = yes; Cohen's kappa for `intended_use` and `outcome_targeting` on papers both coders rated eligible.

## What would count against the claim
If fewer than 3 advice papers with printed features show outcome targeting, the manuscript states that the pattern is uncommon in print and keeps Study 2 descriptive.
