# Study 2 protocol, amendment 1 (02/12/2026, written after two blind reviews of the first results)

This amendment is post hoc. It was written after the first coding round had produced counts and after two blind reviews criticised the single outcome-targeting variable. The first-round codes are kept and reported unchanged; the amendment adds variables, it does not replace them.

## Reason
Variable 5 (`outcome_targeting`) mixes two failures. A change to an immutable feature (age, sex) is already caught by the standard constraint-violation count; a change to an indicator without a lever that reaches it is the failure the audit is designed to find. The first round also admitted summary statistics (necessity scores, aggregate shares) as evidence, although the protocol's unit is a presented counterfactual.

## New variables (coded on the 23 papers with intended use advice or unclear and printed features)
5a. `ot_indicator` (yes/no/unclear): at least one **individually presented** counterfactual (a table row, a worked example, a figure with readable values, or a sentence describing one counterfactual) changes an `indicator` feature, and none of the `lever`, `treatable` or `intervention` features changed in that same counterfactual is a recognised clinical route to that indicator. Coders state the counterfactual, the indicator and the co-changed features. A lever counts as a route only if a clinician would expect it to change that indicator (weight loss to fasting glucose: yes; fewer study hours to grade point average: coder's judgement, explained).
5b. `ot_immutable` (yes/no/unclear): at least one individually presented counterfactual changes an `immutable` feature.
5c. `ot_summary_only` (yes/no): the only evidence of indicator targeting is a summary statistic, not an individually presented counterfactual. If yes, `ot_indicator` is `unclear`.

Role clarifications: serum bilirubin in neonatal jaundice is `treatable` (phototherapy) when the paper names a treatment, otherwise `indicator`; grade point average and academic pressure in a student-depression model are `indicator`-like but non-clinical, and the coder flags them.

## Third coder
A third coder (a different model of the same vendor's family than coders A and B, disclosed) codes 5a–5c independently from the full texts. Final 5a–5c values: agreement of the third coder with the first-round adjudicated codes where they map, otherwise a logged adjudication.

## Reporting
Headline: `ot_indicator` = yes among advice-only papers (denominator 21) and among advice-or-unclear papers (denominator 23). `ot_immutable` reported separately. Cohen's kappa reported on the 23 papers only.
