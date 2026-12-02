# Verbatim prompts given to the language-model coders and reviewers (Study 2, P7, 02/12/2026)

All agents were Claude models (Anthropic) run through Claude Code on 02/12/2026 with default sampling settings. Coders A, B and the adjudicator used the session model Claude Opus 5.5 (claude-opus-5-5); coder C used Claude Sonnet 5.5 (claude-sonnet-5-5). Each agent started with no conversation history; it saw only the prompt below and the files it names. The two rounds of blind manuscript review were also run by Claude Opus 5.5 agents; they are internal pre-submission checks, not journal peer review.

## Coder A batch 1
model override: none (session model)

```
You are an independent coder in a literature content analysis. Work only from files; do not search the web.

Read the coding protocol: D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md (follow it exactly; it defines every variable and role).
Papers to code: D:/evisyn/work/p7-practice-audit/study2/coding/batch1.json (each entry has id, doi, title, and a `fulltext` path relative to D:/evisyn/work/p7-practice-audit/study2/). Code the papers in the order listed.

For each paper, open its full-text file. Locate the passages about counterfactuals (search for "counterfactual", "DiCE", "what-if", "recourse", "actionable", "minimal change") and read those sections and any table/figure captions that list changed features. Read enough surrounding text to judge intended use honestly. Do not guess: if the text does not say, code "unclear" or "no" as the protocol says, and explain in `note`.

Write ONE JSON file: D:/evisyn/work/p7-practice-audit/study2/coding/coderA_batch1.json — a list of objects, one per paper, with keys:
id, doi, eligible (yes/no), eligible_reason, intended_use (advice/model_inspection/unclear/null if not eligible), intended_use_quote (verbatim ≤25 words, from the text), features_printed (yes/no/null), changed_features (list of {feature, role, direction_if_stated}), outcome_targeting (yes/no/unclear/null), outcome_targeting_example (short description of one counterfactual, or null), restricts_features (yes/no/unclear/null), restricts_quote, reports_actionability_metric (yes/no/null), note.

Quotes must be copied verbatim from the file. Keep the final message to a 3-line summary (counts of eligible, advice, outcome_targeting yes). Do not write any other file.
```

## Coder A batch 2
model override: none (session model)

```
You are an independent coder in a literature content analysis. Work only from files; do not search the web.

Read the coding protocol: D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md (follow it exactly; it defines every variable and role).
Papers to code: D:/evisyn/work/p7-practice-audit/study2/coding/batch2.json (each entry has id, doi, title, and a `fulltext` path relative to D:/evisyn/work/p7-practice-audit/study2/). Code the papers in the order listed.

For each paper, open its full-text file. Locate the passages about counterfactuals (search for "counterfactual", "DiCE", "what-if", "recourse", "actionable", "minimal change") and read those sections and any table/figure captions that list changed features. Read enough surrounding text to judge intended use honestly. Do not guess: if the text does not say, code "unclear" or "no" as the protocol says, and explain in `note`.

Write ONE JSON file: D:/evisyn/work/p7-practice-audit/study2/coding/coderA_batch2.json — a list of objects, one per paper, with keys:
id, doi, eligible (yes/no), eligible_reason, intended_use (advice/model_inspection/unclear/null if not eligible), intended_use_quote (verbatim ≤25 words, from the text), features_printed (yes/no/null), changed_features (list of {feature, role, direction_if_stated}), outcome_targeting (yes/no/unclear/null), outcome_targeting_example (short description of one counterfactual, or null), restricts_features (yes/no/unclear/null), restricts_quote, reports_actionability_metric (yes/no/null), note.

Quotes must be copied verbatim from the file. Keep the final message to a 3-line summary (counts of eligible, advice, outcome_targeting yes). Do not write any other file.
```

## Coder A batch 3
model override: none (session model)

```
You are an independent coder in a literature content analysis. Work only from files; do not search the web.

Read the coding protocol: D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md (follow it exactly; it defines every variable and role).
Papers to code: D:/evisyn/work/p7-practice-audit/study2/coding/batch3.json (each entry has id, doi, title, and a `fulltext` path relative to D:/evisyn/work/p7-practice-audit/study2/). Code the papers in the order listed.

For each paper, open its full-text file. Locate the passages about counterfactuals (search for "counterfactual", "DiCE", "what-if", "recourse", "actionable", "minimal change") and read those sections and any table/figure captions that list changed features. Read enough surrounding text to judge intended use honestly. Do not guess: if the text does not say, code "unclear" or "no" as the protocol says, and explain in `note`.

Write ONE JSON file: D:/evisyn/work/p7-practice-audit/study2/coding/coderA_batch3.json — a list of objects, one per paper, with keys:
id, doi, eligible (yes/no), eligible_reason, intended_use (advice/model_inspection/unclear/null if not eligible), intended_use_quote (verbatim ≤25 words, from the text), features_printed (yes/no/null), changed_features (list of {feature, role, direction_if_stated}), outcome_targeting (yes/no/unclear/null), outcome_targeting_example (short description of one counterfactual, or null), restricts_features (yes/no/unclear/null), restricts_quote, reports_actionability_metric (yes/no/null), note.

Quotes must be copied verbatim from the file. Keep the final message to a 3-line summary (counts of eligible, advice, outcome_targeting yes). Do not write any other file.
```

## Coder A batch 4
model override: none (session model)

```
You are an independent coder in a literature content analysis. Work only from files; do not search the web.

Read the coding protocol: D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md (follow it exactly; it defines every variable and role).
Papers to code: D:/evisyn/work/p7-practice-audit/study2/coding/batch4.json (each entry has id, doi, title, and a `fulltext` path relative to D:/evisyn/work/p7-practice-audit/study2/). Code the papers in the order listed.

For each paper, open its full-text file. Locate the passages about counterfactuals (search for "counterfactual", "DiCE", "what-if", "recourse", "actionable", "minimal change") and read those sections and any table/figure captions that list changed features. Read enough surrounding text to judge intended use honestly. Do not guess: if the text does not say, code "unclear" or "no" as the protocol says, and explain in `note`.

Write ONE JSON file: D:/evisyn/work/p7-practice-audit/study2/coding/coderA_batch4.json — a list of objects, one per paper, with keys:
id, doi, eligible (yes/no), eligible_reason, intended_use (advice/model_inspection/unclear/null if not eligible), intended_use_quote (verbatim ≤25 words, from the text), features_printed (yes/no/null), changed_features (list of {feature, role, direction_if_stated}), outcome_targeting (yes/no/unclear/null), outcome_targeting_example (short description of one counterfactual, or null), restricts_features (yes/no/unclear/null), restricts_quote, reports_actionability_metric (yes/no/null), note.

Quotes must be copied verbatim from the file. Keep the final message to a 3-line summary (counts of eligible, advice, outcome_targeting yes). Do not write any other file.
```

## Coder B batch 1
model override: none (session model)

```
You are an independent second coder in a literature content analysis. Another coder is working separately; do not open any file in D:/evisyn/work/p7-practice-audit/study2/coding/ except batch1.json and your own output. Work only from files; do not search the web.

Protocol (follow exactly; it defines every variable and feature role): D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md
Papers: D:/evisyn/work/p7-practice-audit/study2/coding/batch1.json (fields id, doi, title, `fulltext` path relative to D:/evisyn/work/p7-practice-audit/study2/). Code them in REVERSE order of the list.

For each paper, read the full text around every mention of counterfactuals (search "counterfactual", "DiCE", "what-if", "recourse", "actionable", "minimal change", "alternative scenario"), including tables and figure captions listing changed features, plus the abstract, discussion and conclusion where the authors say what the counterfactuals are for. Base every code on the text; when the text does not settle it, use "unclear" and explain.

Write ONE JSON file: D:/evisyn/work/p7-practice-audit/study2/coding/coderB_batch1.json — a list, one object per paper, keys:
id, doi, eligible (yes/no), eligible_reason, intended_use (advice/model_inspection/unclear/null), intended_use_quote (verbatim ≤25 words), features_printed (yes/no/null), changed_features (list of {feature, role, direction_if_stated}), outcome_targeting (yes/no/unclear/null), outcome_targeting_example, restricts_features (yes/no/unclear/null), restricts_quote, reports_actionability_metric (yes/no/null), note.
Quotes verbatim from the file. Final message: 3-line summary only. Write no other file.
```

## Coder B batch 2
model override: none (session model)

```
You are an independent second coder in a literature content analysis. Another coder is working separately; do not open any file in D:/evisyn/work/p7-practice-audit/study2/coding/ except batch2.json and your own output. Work only from files; do not search the web.

Protocol (follow exactly; it defines every variable and feature role): D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md
Papers: D:/evisyn/work/p7-practice-audit/study2/coding/batch2.json (fields id, doi, title, `fulltext` path relative to D:/evisyn/work/p7-practice-audit/study2/). Code them in REVERSE order of the list.

For each paper, read the full text around every mention of counterfactuals (search "counterfactual", "DiCE", "what-if", "recourse", "actionable", "minimal change", "alternative scenario"), including tables and figure captions listing changed features, plus the abstract, discussion and conclusion where the authors say what the counterfactuals are for. Base every code on the text; when the text does not settle it, use "unclear" and explain.

Write ONE JSON file: D:/evisyn/work/p7-practice-audit/study2/coding/coderB_batch2.json — a list, one object per paper, keys:
id, doi, eligible (yes/no), eligible_reason, intended_use (advice/model_inspection/unclear/null), intended_use_quote (verbatim ≤25 words), features_printed (yes/no/null), changed_features (list of {feature, role, direction_if_stated}), outcome_targeting (yes/no/unclear/null), outcome_targeting_example, restricts_features (yes/no/unclear/null), restricts_quote, reports_actionability_metric (yes/no/null), note.
Quotes verbatim from the file. Final message: 3-line summary only. Write no other file.
```

## Coder B batch 3
model override: none (session model)

```
You are an independent second coder in a literature content analysis. Another coder is working separately; do not open any file in D:/evisyn/work/p7-practice-audit/study2/coding/ except batch3.json and your own output. Work only from files; do not search the web.

Protocol (follow exactly; it defines every variable and feature role): D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md
Papers: D:/evisyn/work/p7-practice-audit/study2/coding/batch3.json (fields id, doi, title, `fulltext` path relative to D:/evisyn/work/p7-practice-audit/study2/). Code them in REVERSE order of the list.

For each paper, read the full text around every mention of counterfactuals (search "counterfactual", "DiCE", "what-if", "recourse", "actionable", "minimal change", "alternative scenario"), including tables and figure captions listing changed features, plus the abstract, discussion and conclusion where the authors say what the counterfactuals are for. Base every code on the text; when the text does not settle it, use "unclear" and explain.

Write ONE JSON file: D:/evisyn/work/p7-practice-audit/study2/coding/coderB_batch3.json — a list, one object per paper, keys:
id, doi, eligible (yes/no), eligible_reason, intended_use (advice/model_inspection/unclear/null), intended_use_quote (verbatim ≤25 words), features_printed (yes/no/null), changed_features (list of {feature, role, direction_if_stated}), outcome_targeting (yes/no/unclear/null), outcome_targeting_example, restricts_features (yes/no/unclear/null), restricts_quote, reports_actionability_metric (yes/no/null), note.
Quotes verbatim from the file. Final message: 3-line summary only. Write no other file.
```

## Coder B batch 4
model override: none (session model)

```
You are an independent second coder in a literature content analysis. Another coder is working separately; do not open any file in D:/evisyn/work/p7-practice-audit/study2/coding/ except batch4.json and your own output. Work only from files; do not search the web.

Protocol (follow exactly; it defines every variable and feature role): D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md
Papers: D:/evisyn/work/p7-practice-audit/study2/coding/batch4.json (fields id, doi, title, `fulltext` path relative to D:/evisyn/work/p7-practice-audit/study2/). Code them in REVERSE order of the list.

For each paper, read the full text around every mention of counterfactuals (search "counterfactual", "DiCE", "what-if", "recourse", "actionable", "minimal change", "alternative scenario"), including tables and figure captions listing changed features, plus the abstract, discussion and conclusion where the authors say what the counterfactuals are for. Base every code on the text; when the text does not settle it, use "unclear" and explain.

Write ONE JSON file: D:/evisyn/work/p7-practice-audit/study2/coding/coderB_batch4.json — a list, one object per paper, keys:
id, doi, eligible (yes/no), eligible_reason, intended_use (advice/model_inspection/unclear/null), intended_use_quote (verbatim ≤25 words), features_printed (yes/no/null), changed_features (list of {feature, role, direction_if_stated}), outcome_targeting (yes/no/unclear/null), outcome_targeting_example, restricts_features (yes/no/unclear/null), restricts_quote, reports_actionability_metric (yes/no/null), note.
Quotes verbatim from the file. Final message: 3-line summary only. Write no other file.
```

## Third reading adjudication
model override: none (session model)

```
You are the third reader (adjudicator) in a literature content analysis. Work only from local files; no web.

Protocol (authoritative; apply literally): D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md
Two independent coders' outputs: D:/evisyn/work/p7-practice-audit/study2/coding/coderA_batch{1..4}.json and coderB_batch{1..4}.json. Full-text paths are in D:/evisyn/work/p7-practice-audit/study2/manifest.json (field `fulltext`, relative to the study2 folder).

Papers with disagreements and the variables in dispute (A|B):
S08 eligible yes|no (what-if sensitivity runs vs counterfactuals)
S13 intended_use advice|unclear; outcome_targeting unclear|yes
S20 reports_actionability_metric yes|no
S22 outcome_targeting unclear|yes
S27 restricts_features unclear|yes
S33 features_printed no|yes; outcome_targeting NA|unclear
S34 restricts_features unclear|yes
S36 intended_use unclear|advice
S41 outcome_targeting unclear|no
S43 outcome_targeting yes|unclear (depends on role of white blood cell count)
S51 outcome_targeting unclear|no (figures not in text file)
S53 outcome_targeting unclear|no

Also re-check these agreed borderline calls and flag (do not change unless the protocol clearly requires it): S10 eligibility (data called "simulated"), S49 eligibility (EHR time series), S30 outcome_targeting=yes driven only by age changed alongside BMI/activity. On S30, apply rule 5 literally: "at least one presented counterfactual changes an indicator (or immutable) feature without changing a lever, treatable or intervention feature that could produce it" — a lever cannot produce a change in age, so say what the literal rule gives and also whether S30 has any indicator change.

For each disputed paper: read both coders' entries and quotes, then the relevant parts of the full text, and decide each disputed variable. Where the text genuinely cannot settle it, the final code is "unclear" (counted as not-yes).

Write D:/evisyn/work/p7-practice-audit/study2/coding/adjudication.json: a list of {id, variable, coderA, coderB, final, reason (≤40 words, cite the text)}, plus entries for the borderline re-checks with variable "check_<name>". Write no other file. Final message: a short table of finals.
```

## Blind review: JBHI editor
model override: none (session model)

```
Act as the Editor-in-Chief of IEEE Journal of Biomedical and Health Informatics doing the quick desk screen of a new submission, then as an Associate Editor deciding whether to send it out. Read only:
- Manuscript: D:/20-study/uit/research/diabetesxai/paper7/thieuanhvan_diabetesxai_paper7_journal_jbhi_en_v1_20261202_1530.md
- JBHI guide notes: files in D:/20-study/uit/research/_shared/journal-guides/jbhi/
You may web-search to check JBHI's scope and recently published counterfactual/explainability papers, and to check whether the novelty claims hold against prior work.

Be blunt and specific. Report: (1) desk decision (desk reject / send to review) with the reason an editor would write; (2) a table of 5 criteria scored 1–5: fit to JBHI scope, novelty versus prior work (name competitors with DOI), soundness of evidence, significance for health informatics practice, presentation/length against JBHI limits (≤8 pages, abstract ≤250 words); (3) the top 5 problems, each with the exact fix; (4) final verdict in one of: NỘP ĐƯỢC (ready to submit), SỬA NHỎ (minor fixes), SỬA LỚN (major fixes), KHÔNG NỘP (do not submit here). Write no files. Keep the report under 700 words.
```

## Blind review: methods reviewer
model override: none (session model)

```
Act as a methods reviewer (explainable ML and algorithmic recourse, plus systematic-review methodology) for IEEE Journal of Biomedical and Health Informatics. Read:
- Manuscript: D:/20-study/uit/research/diabetesxai/paper7/thieuanhvan_diabetesxai_paper7_journal_jbhi_en_v1_20261202_1530.md
- Study 2 materials (to check that the manuscript reports them faithfully): D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md, coding/final_codes.csv, coding/adjudication.json, coding/coderA_batch*.json, coding/coderB_batch*.json
- Study 1 numbers: D:/evisyn/work/p7-practice-audit/carla_null/carla_null_results.json
Do not modify any file.

Check: (a) every number in Sections 4–5 and the abstract against the result files; list any mismatch; (b) whether the outcome-targeting rule is applied consistently, especially the immutable clause (age/sex changes) and summary-score evidence, and whether 16/23 and the 12–16 range are defensible; (c) whether LLM coders with κ values reported are acceptable for JBHI and what extra validation would be demanded; (d) the weakest inference in the paper; (e) anything overclaimed. Then give a 5-criterion table scored 1–5 (originality, methodological rigour, validity of conclusions, reproducibility, clarity), the top 5 required revisions with exact fixes, and a verdict: NỘP ĐƯỢC, SỬA NHỎ, SỬA LỚN or KHÔNG NỘP. Under 900 words.
```

## Coder C batch 1 (amendment)
model override: sonnet

```
You are an independent coder in a literature content analysis. Do not open any file in D:/evisyn/work/p7-practice-audit/study2/coding/ except batchC1.json and your own output. No web.

Read the protocol D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md (for roles in variable 4) and its amendment D:/evisyn/work/p7-practice-audit/study2/protocol_study2_amendment1_en_20261202.md (variables 5a, 5b, 5c). Papers: D:/evisyn/work/p7-practice-audit/study2/coding/batchC1.json (fulltext paths relative to D:/evisyn/work/p7-practice-audit/study2/).

For each paper, find every individually presented counterfactual (tables, worked examples, readable figure values in text, sentences describing a single counterfactual). Search the text for "counterfactual", "DiCE", "what-if", "recourse", "scenario". List the changed features of each presented counterfactual with roles, then code 5a, 5b, 5c strictly as defined.

Write D:/evisyn/work/p7-practice-audit/study2/coding/coderC_batchC1.json: list of {id, presented_cfs: [{where (table/figure/text location), changed: [{feature, role, before_after_if_given}]}], ot_indicator, ot_indicator_evidence (≤40 words, cite location), ot_immutable, ot_immutable_evidence, ot_summary_only, role_flags, note}. Write no other file. Final message: 3 lines.
```

## Coder C batch 2 (amendment)
model override: sonnet

```
You are an independent coder in a literature content analysis. Do not open any file in D:/evisyn/work/p7-practice-audit/study2/coding/ except batchC2.json and your own output. No web.

Read the protocol D:/evisyn/work/p7-practice-audit/study2/protocol_study2_en_v1_20261202.md (for roles in variable 4) and its amendment D:/evisyn/work/p7-practice-audit/study2/protocol_study2_amendment1_en_20261202.md (variables 5a, 5b, 5c). Papers: D:/evisyn/work/p7-practice-audit/study2/coding/batchC2.json (fulltext paths relative to D:/evisyn/work/p7-practice-audit/study2/).

For each paper, find every individually presented counterfactual (tables, worked examples, readable figure values in text, sentences describing a single counterfactual). Search the text for "counterfactual", "DiCE", "what-if", "recourse", "scenario". List the changed features of each presented counterfactual with roles, then code 5a, 5b, 5c strictly as defined.

Write D:/evisyn/work/p7-practice-audit/study2/coding/coderC_batchC2.json: list of {id, presented_cfs: [{where (table/figure/text location), changed: [{feature, role, before_after_if_given}]}], ot_indicator, ot_indicator_evidence (≤40 words, cite location), ot_immutable, ot_immutable_evidence, ot_summary_only, role_flags, note}. Write no other file. Final message: 3 lines.
```

## Blind review round 2: editor
model override: none (session model)

```
Act as the Editor-in-Chief of IEEE Journal of Biomedical and Health Informatics doing the quick desk screen of a new submission, then as an Associate Editor deciding whether to send it out. Read only:
- Manuscript: D:/20-study/uit/research/diabetesxai/paper7/thieuanhvan_diabetesxai_paper7_journal_jbhi_en_v1_20261202_1530.md
- JBHI guide notes: files in D:/20-study/uit/research/_shared/journal-guides/jbhi/
You may web-search to check JBHI's scope, recent counterfactual/explainability papers in JBHI, and whether the novelty claims hold against prior work.

Be blunt and specific. Report: (1) desk decision (desk reject / send to review) with the reason an editor would write; (2) a table of 5 criteria scored 1–5: fit to JBHI scope, novelty versus prior work (name competitors with DOI), soundness of evidence, significance for health informatics practice, presentation/length against JBHI limits (≤8 pages two-column, abstract ≤250 words, no abbreviations in abstract); (3) the top 5 problems, each with the exact fix; (4) final verdict in one of: NỘP ĐƯỢC (ready to submit), SỬA NHỎ (minor fixes), SỬA LỚN (major fixes), KHÔNG NỘP (do not submit here). Write no files. Under 700 words.
```

## Blind review round 2: methods
model override: none (session model)

```
Act as a methods reviewer (explainable ML, algorithmic recourse, systematic-review methodology) for IEEE Journal of Biomedical and Health Informatics. Do not modify any file. Read:
- Manuscript: D:/20-study/uit/research/diabetesxai/paper7/thieuanhvan_diabetesxai_paper7_journal_jbhi_en_v1_20261202_1530.md
- Study 1 results: D:/evisyn/work/p7-practice-audit/carla_null/carla_null_results.json and D:/evisyn/work/p7-practice-audit/backends/backends_results.json (scripts in the same folders); per-CF data in C:/Repos/uit/diabetes-xai-dependencygraph/outputs/raw_cf_*.csv and D:/evisyn/work/p7-practice-audit/backends/raw_cf_*_genetic.csv; audit code C:/Repos/uit/diabetes-xai-dependencygraph/src/depgraph/
- Study 2: D:/evisyn/work/p7-practice-audit/study2/ (protocol_study2_en_v1_20261202.md, protocol_study2_amendment1_en_20261202.md, coding/final_codes.csv, coding/adjudication.json, coding/amendment1_final.json, coding/coder*_*.json)

Check: (a) every number in the abstract and Sections 4–5 against the files; list each mismatch; (b) whether the claims follow from the evidence, especially Section 4.5 (two generators, nulls) and Section 5 (amendment, 11/23); (c) whether the disclosure of LLM coders and the post hoc amendment is adequate for JBHI; (d) the weakest inference; (e) overclaims. Then a 5-criterion table scored 1–5 (originality, methodological rigour, validity of conclusions, reproducibility, clarity), the top 5 required revisions with exact fixes, and a verdict: NỘP ĐƯỢC, SỬA NHỎ, SỬA LỚN or KHÔNG NỘP. Under 900 words.
```
