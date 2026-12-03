# Guideline-sourced route graph: UCI Heart Disease (Cleveland) and UCI Chronic Kidney Disease

Built 03/12/2026. Companion file: `route_edges_heart_ckd_20261203.json` (same edges, machine-readable).

Edge rule: `u -> v` means a guideline recognises acting on `u` (treating the treatable condition `u`) as a way to change indicator `v`. Every edge below cites a recommendation number or a page that was read in the guideline text (PDF extracted with pdftotext). Quotes are verbatim with superscript reference numbers removed. Page numbers are journal supplement pages (Kidney Int S-pages; Circulation e-pages).

## Sources read

| Code | Guideline | Copy read | Status |
|---|---|---|---|
| CCD2023 | 2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for the Management of Patients With Chronic Coronary Disease. Circulation 2023;148:e9-e119. [doi:10.1161/CIR.0000000000001168](https://doi.org/10.1161/CIR.0000000000001168) | ahajournals.org and jacc.org returned HTTP 403 (bot check; not bypassed). Not in PMC (PMC ID converter: "Identifier not found"). Read the open Circulation PDF hosted at [nmhs.cloud-cme.com](https://nmhs.cloud-cme.com/assets/nmhs/pdf/2023Guidelineforthemanagementofpatientswithchroniccoronarydisease.pdf) (title page, author list and Circulation footers match the published version). | Full text searched |
| PP2019 | 2019 ACC/AHA Guideline on the Primary Prevention of Cardiovascular Disease. Circulation 2019;140:e596-e646. [doi:10.1161/CIR.0000000000000678](https://doi.org/10.1161/CIR.0000000000000678), [PMC7734661](https://pmc.ncbi.nlm.nih.gov/articles/PMC7734661/) | PMC HTML, first 200,000 of 534,341 characters (Sections 1 to 4.5 incl. 4.2 diabetes, 4.3 cholesterol, 4.4 blood pressure) | Partial |
| KDIGO-CKD2024 | KDIGO 2024 CKD Evaluation and Management. Kidney Int 2024;105(4S):S117-S314. [doi:10.1016/j.kint.2023.10.018](https://doi.org/10.1016/j.kint.2023.10.018) | [kdigo.org PDF](https://kdigo.org/wp-content/uploads/2024/03/KDIGO-2024-CKD-Guideline.pdf) | Full text searched |
| KDIGO-BP2021 | KDIGO 2021 Blood Pressure in CKD. Kidney Int 2021;99:S1-S87. [doi:10.1016/j.kint.2020.11.003](https://doi.org/10.1016/j.kint.2020.11.003) | [kdigo.org PDF](https://kdigo.org/wp-content/uploads/2016/10/KDIGO-2021-BP-GL.pdf) | Full text searched (KDIGO 2024 §3.4 and §3.6 defer to it) |
| KDIGO-DM2022 | KDIGO 2022 Diabetes Management in CKD. Kidney Int 2022;102(5S):S1-S127. [doi:10.1016/j.kint.2022.06.008](https://doi.org/10.1016/j.kint.2022.06.008) | [kdigo.org PDF](https://kdigo.org/wp-content/uploads/2022/10/KDIGO-2022-Clinical-Practice-Guideline-for-Diabetes-Management-in-CKD.pdf) | Full text searched |
| KDIGO-AN2026 | KDIGO 2026 Anemia in CKD (replaces the 2012 guideline). Kidney Int 2026;109(1S):S1-S99. [doi:10.1016/j.kint.2025.06.006](https://doi.org/10.1016/j.kint.2025.06.006) | [kdigo.org PDF](https://kdigo.org/wp-content/uploads/2026/04/KDIGO-2026-Anemia-in-CKD-Guideline.pdf) | Full text searched |
| KDIGO-AN2012 | KDIGO 2012 Anemia in CKD. Kidney Int Suppl 2012;2:279-335. [doi:10.1038/kisup.2012.37](https://doi.org/10.1038/kisup.2012.37) | [kdigo.org PDF](https://kdigo.org/wp-content/uploads/2016/10/KDIGO-2012-Anemia-Guideline-English.pdf) | Searched for haematocrit only (superseded) |

---

## Dataset 1: UCI Heart Disease (Cleveland)

### Final roles

| Feature | Proposed role | Final role | Note |
|---|---|---|---|
| age | immutable | immutable | |
| sex | immutable | immutable | |
| trestbps | treatable | treatable (hypertension) | CCD2023 §4.2.7 Rec 2: BP target <130/<80 mm Hg (COR 1, LOE B-R), e42 |
| chol | treatable | treatable (dyslipidaemia) | CCD2023 §4.2.6 Rec 1 targets LDL-C, not total cholesterol; `chol` is total serum cholesterol, so it is a proxy for the treated quantity |
| fbs | treatable | treatable (hyperglycaemia/diabetes) | Binary (>120 mg/dl). CCD2023 §4.2.8 recommends SGLT2i/GLP-1 RA in T2D for MACE, not a glucose target |
| cp | indicator | indicator | |
| restecg | indicator | indicator | Value 2 (LVH by Estes) reflects hypertension-mediated damage; no guideline route found (see rejected) |
| thalach | indicator | indicator | |
| exang | indicator | indicator | |
| oldpeak | indicator | indicator | |
| slope | indicator | indicator | |
| ca | indicator | indicator, suggest treating as fixed within the counterfactual horizon | Coronary anatomy; no guideline text links risk-factor treatment to the number of stenosed vessels. Revascularisation is not a feature |
| thal | indicator | indicator | A fixed defect (6) usually means scar from prior infarction (history-like); a reversible defect (7) means inducible ischaemia. No guideline route from trestbps/chol/fbs found |

No change to the proposed roles is forced by the guideline. The two suggestions (`ca` fixed, `thal`=6 history-like) are judgement, not guideline text.

### Edge table

**No edges.** Neither CCD2023 nor the parts of PP2019 that were read recognise treatment of blood pressure, cholesterol or blood glucose as a way to change angina, exercise capacity, exercise ST depression, ST slope, perfusion defects or vessel count. All three risk-factor recommendations are framed around hard outcomes (MACE, CVD events, death):

| Treatable | Guideline, Rec | Grade | What it targets (quote) | Page |
|---|---|---|---|---|
| chol | CCD2023 §4.2.6 Rec 1 | COR 1, LOE A | "high-intensity statin therapy is recommended with the aim of achieving a 50% reduction in LDL-C levels to reduce the risk of MACE" | e37 |
| trestbps | CCD2023 §4.2.7 Rec 2 | COR 1, LOE B-R | "a BP target of <130/<80 mm Hg is recommended to reduce CVD events and all-cause death" | e42 |
| fbs | CCD2023 §4.2.8 Rec 1 | COR 1, LOE A | "an SGLT2 inhibitor or a GLP-1 receptor agonist with proven cardiovascular benefit is recommended to reduce the risk of MACE" | e43 |

### Borderline candidate (not entered as an edge)

| u | v | Guideline, Rec | Grade | Quote | Page | Why not an edge |
|---|---|---|---|---|---|---|
| trestbps | cp, exang, oldpeak (and possibly thalach) | CCD2023 §4.2.7 Rec 3 (ACEi, ARB or beta blockers first-line for hypertension with compelling indications, e.g. angina); supportive text 3 | COR 1, LOE B-R | "given their ability to reduce angina, improve angina-free exercise tolerance, reduce exertion-related myocardial ischemia" | Rec e42; text e43 | The effect belongs to the drug class (beta blocker is an antianginal agent, also recommended in §4.3.6 Rec 1 for angina relief, e60), not to lowering BP. Antianginal drugs are not features, so the effect cannot be routed through `trestbps`. If the paper wants a drug-mediated tier, this is the only candidate in Dataset 1. The guideline text read does not say beta blockers lower peak heart rate, so `thalach` is not supported by a quote |

### Candidate edges rejected

| Candidate | Reason |
|---|---|
| chol (lipid lowering) -> cp, exang, oldpeak, thalach, slope, thal | §4.2.6 recommendations and synopsis target LDL-C and MACE only; no text on angina, ischaemia or exercise capacity |
| chol -> ca (stenosis regression) | No recommendation. §4.1 synopsis lists "progression of atherosclerosis" as a general treatment goal (e23), not tied to lipid therapy or to a measurable vessel count. The only plaque-change statements found concern cardiac allograft vasculopathy (§6.9, e77-e78, IVUS plaque volume) and biologic DMARDs in rheumatoid arthritis (e77), neither applicable |
| trestbps (BP lowering) -> any indicator | §4.2.7 Rec 1 and 2 target BP level, CVD events and death |
| trestbps -> restecg (LVH regression) | CCD2023 mentions LVH only as a risk-stratification finding (§3.2 table, e22); no regression statement |
| fbs (glucose treatment) -> any indicator | §4.2.8 targets MACE, HF and kidney outcomes; it states SGLT2i "do not appear to primarily reduce atherosclerosis" (e44) |
| antianginal drugs, revascularisation -> cp, exang, oldpeak, thalach, ca | Not features of the dataset (excluded by design) |
| PP2019 BP, cholesterol, diabetes sections -> any indicator | Sections 4.2 to 4.4 target ASCVD risk (e.g. §4.4 Rec 2, COR I, LOE A for SBP: "use of BP-lowering medications is recommended for primary prevention of CVD"); no angina/ischaemia/exercise-test outcome found |

### Not checked (Dataset 1)

- The official ahajournals.org and jacc.org full texts (HTTP 403). The CCD2023 text used is the open PDF copy named above; its Online Data Supplement was not read.
- PP2019: characters 200,000 to 534,341 of the PMC page (mostly later sections, tables and references) were not read.
- Population fit: the Cleveland cohort is people referred for angiography; many have no coronary disease (target = 0). CCD2023 applies only to people with established chronic coronary disease. No suspected-CAD/chest-pain guideline (2021 AHA/ACC chest pain guideline) was read.

---

## Dataset 2: UCI Chronic Kidney Disease (400 records)

### Final roles

| Feature | Proposed role | Final role | Note |
|---|---|---|---|
| age | immutable | immutable | |
| cad | immutable | immutable (history) | |
| bp | treatable | treatable (BP level) | In this file `bp` has modes 80 (n=116) and 70 (n=112), max 180, so it is probably diastolic; KDIGO targets are systolic (KDIGO-BP2021 Rec 3.1.1). Coupled to `htn` |
| htn | treatable | treatable (hypertension diagnosis) | Treated hypertension usually remains `htn = yes`; the guideline treats the condition, it does not remove the diagnosis. Coupling: a counterfactual that changes `bp` should not require `htn` to flip |
| dm | treatable | treatable (diabetes) | Same caveat: treatment controls glycaemia, the diagnosis usually stays. Coupled to `bgr` |
| bgr | treatable | treatable (glucose level), proxy | KDIGO-DM2022 Rec 2.2.1 targets HbA1c, not random glucose |
| ane | treatable | treatable, but definitionally coupled to `hemo` | KDIGO-AN2026 defines anaemia by Hb (<13 g/dl men, <12 g/dl women; S19 Figure, S30 text). In this file `ane` is a clinician flag, not a clean Hb cut-off (`ane = no` records have Hb down to 5.6 g/dl). A counterfactual flip `ane: yes -> no` must be accompanied by a rise in `hemo` |
| sc | indicator | **outcome-defining indicator** | CKD criterion "GFR <60 ml/min per 1.73 m2" (KDIGO-CKD2024 Table 1, S137); GFR is estimated from SCr (Practice Point 1.2.2.1, S151: "Use serum creatinine (SCr) and an estimating equation for initial assessment of GFR") |
| al | indicator | **outcome-defining indicator** | CKD criterion "Albuminuria (ACR ≥30 mg/g)" (Table 1, S137). Dipstick 0-5 here, not ACR |
| rbc | indicator | indicator, definition-linked | Table 1 lists "Urine sediment abnormalities" and "Persistent hematuria" as markers of kidney damage (S137) |
| bu | indicator | indicator, outcome-proximal but **not** outcome-defining | Urea is not among the KDIGO 2024 CKD criteria (Table 1) and is not used for eGFR. It tracks kidney function and protein intake |
| sg, su, pc, pcc, ba, sod, pot, hemo, pcv, wbcc, rbcc, appet, pe | indicator | indicator | `pot` and `sod` would be definition-linked only if caused by a tubular disorder (Table 1), which the data cannot show |

Answer to the outcome question: `sc` should be called an outcome-defining indicator (via eGFR), and so should `al`. `bu` is not part of the KDIGO definition; call it outcome-proximal. The UCI label (`ckd`/`notckd`) derivation is not documented in the dataset files, so whether the label was assigned from these exact values cannot be checked.

### Edge table

| # | u | v | Guideline | Rec / section, page | Grade | Mechanism | Quote |
|---|---|---|---|---|---|---|---|
| 1 | htn | al | KDIGO-DM2022 | Rec 1.2.1 (ACEi or ARB "in patients with diabetes, hypertension, and albuminuria"), rationale, S32 | 1B | Drug class (RASi) | "both ACEi and ARBs are effective in the reduction of albuminuria and even reversal of moderately increased albuminuria" |
| 1 | (same) | | KDIGO-BP2021 | Rec 3.2.3 (RASi for high BP, CKD, A2-A3, with diabetes), evidence text, S50 | 1B | Drug class (RASi) | "ACEi also reduces albuminuria in the CKD population with diabetes." |
| 2 | bp | al | KDIGO-BP2021 | Rec 3.1.1 (target SBP <120 mm Hg), rationale on eGFR dip, S40 | 2B (rec); albuminuria effect is narrative | BP lowering itself | "Albuminuria during follow-up was lower, instead of higher, in the intensive SBP arm than in the standard SBP treatment arm in SPRINT." |
| 3 | dm | al | KDIGO-DM2022 | Rec 2.2.1 (individualised HbA1c target <6.5% to <8.0%), quality-of-evidence text, S61 | 1C (rec); evidence for albuminuria rated moderate in the text | Glycaemic control | "HbA1c <7.0% decreased the incidence of nonfatal myocardial infarction and onset and progression of moderately increased albuminuria" |
| 4 | bgr | al | KDIGO-DM2022 | Same as edge 3 | 1C | Glycaemic control; `bgr` is a proxy for HbA1c | Same quote as edge 3 |
| 5 | ane | hemo | KDIGO-AN2026 | Rec 2.3 (initiate iron in CKD not on dialysis or on PD), S41; effect size S42 | 2D | Iron | "places a high value on increasing iron availability as a means of increasing Hb" / "Iron probably increases the Hb concentration on average by ~0.65-1.0 g/dl" |
| 5 | (same) | | KDIGO-AN2026 | Rec 3.1.1 (ESA rather than HIF-PHI first line), S50 | 2D | ESA | "ESAs increase Hb compared with placebo in people with anemia and CKD regardless of dialysis status." |
| 6 | ane | pcv | KDIGO-AN2012 | Chapter 3 rationale (Normal Hematocrit Trial), p. 300 | narrative (superseded guideline) | ESA | "The eventually achieved hematocrit values were 31% and 40%, respectively." |

Constraint worth encoding with edge 5: KDIGO-AN2026 Rec 3.3.1 (1D, S24): "we recommend targeting the Hb level to below 11.5 g/dl" for adults treated with ESAs. A counterfactual that raises `hemo` above 11.5 g/dl through ESA treatment is outside guideline practice.

Noise floor for edges 1 to 4: KDIGO-CKD2024 Practice Point 2.1.5 rationale (S197) states that "reductions of the ACR by up to 50% are also consistent with random fluctuation". A one-step change in dipstick `al` may therefore be within measurement noise.

Edge 6 is weak (one trial result in a superseded guideline; KDIGO-AN2012 Chapter 1 advises using Hb rather than haematocrit). Keep it only if the paper accepts narrative support; otherwise treat `pcv` as moving with `hemo` by physiology, which is not guideline-sourced.

### Recognised adverse effects (not route edges)

These are effects the guideline recognises but as harms to monitor, not as ways to improve the indicator. They matter if the counterfactual model lets treatment change other features.

| u | v | Direction | Guideline, Rec / page | Grade | Quote |
|---|---|---|---|---|---|
| htn (RASi) | sc | up (acute) | KDIGO-CKD2024 Practice Point 3.6.4, S159 | Practice Point | "Continue ACEi or ARB therapy unless serum creatinine rises by more than 30% within 4 weeks" |
| htn (RASi) | pot | up | KDIGO-CKD2024 Practice Point 3.6.3, S159 | Practice Point | "Hyperkalemia associated with use of RASi can often be managed by measures to reduce the serum potassium levels" |
| bp (intensive lowering) | sc | up (acute, eGFR down) | KDIGO-CKD2024 Ch. 2 text near Practice Point 2.1.4, S197 | narrative | "Acute eGFR decline after intensive BP control has been observed in people with CKD" |
| dm (SGLT2i) | su | up | KDIGO-DM2022 Rec 1.3.1 section, S38 | narrative | "the induced glycosuria leads to osmotic diuresis and increased urine output" |

### Borderline candidates (not entered as edges)

| u | v | Guideline, page | Grade | Quote | Why not an edge |
|---|---|---|---|---|---|
| dm (SGLT2i) | pe, pot | KDIGO-CKD2024 Rec 3.7.3 rationale, S218 (SGLT2i also recommended for T2D + CKD in Rec 3.7.1, 1A) | narrative | "SGLT2i also favorably reduce BP, uric acid levels, fluid overload, and the risk of serious hyperkalemia." | The effect is a drug-class effect stated for adults with or without diabetes, not an effect of controlling diabetes. "Fluid overload" is broader than pedal oedema |

### Candidate edges rejected

| Candidate | Reason |
|---|---|
| dm / bgr -> su (glucose control lowers urine sugar) | No guideline text recommends lowering glycosuria or treats it as a target. With SGLT2i, now first-line in T2D + CKD (KDIGO-CKD2024 Rec 3.7.1, 1A), urine glucose goes **up** while blood glucose goes down (see adverse-effects table). Suggested handling: treat `su` as a non-actionable indicator whose direction under treatment is undetermined, i.e. no route edge and no monotonic constraint, or exclude it from counterfactual changes |
| htn / bp / dm -> sc or bu (lower creatinine or urea) | Not recognised. RASi and SGLT2i are recommended to slow long-term GFR loss, and their acute effect is a creatinine rise (adverse-effects table). No text says treatment lowers SCr or urea |
| any -> sg, pc, pcc, ba, wbcc, sod, appet | No guideline text links treatment of bp, htn, dm, bgr or ane to these |
| ane -> rbcc | No statement found on red cell count in KDIGO-AN2026 or KDIGO-AN2012 (searched "red blood cell count", "RBC count") |
| htn / bp -> pe (oedema) | Diuretics are the relevant agents and are not features; no text found tying BP lowering itself to oedema |
| Lever-type routes (sodium restriction -> bp, al) | KDIGO-CKD2024 §3.3 text, S211, says sodium reduction lowers BP and albuminuria, but diet is not a dataset feature |
| MRA / finerenone -> al | KDIGO-CKD2024 S220 "MRAs reduce BP and albuminuria in people with CKD"; MRA use is not a feature |

### Not checked (Dataset 2)

- Online supplementary tables of all KDIGO guidelines (evidence profiles) were not read.
- KDIGO-AN2012 was searched only for haematocrit; KDIGO-AN2026 is the current guideline.
- KDIGO 2017 CKD-MBD and KDIGO hyperkalaemia material were not read (no feature in the dataset maps to them except `pot`).
- Whether the UCI CKD label was derived from `sc`/`al` cannot be checked from the dataset documentation available here.
- The sodium and MRA statements were read but not used as edges (not features).

## Change log

- 2026-12-03 (after round-6 review): edge ane → pcv removed. Its only support was a trial description in the superseded KDIGO 2012 anaemia guideline; the 2026 guideline gives no recommendation on packed cell volume. Kept in the JSON under `removed_edges`.
