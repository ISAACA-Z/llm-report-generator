# Codex + GPT-5.6 Sol reference runs

Codex CLI 0.172.0 used high reasoning effort on the [eight original tasks](../heldout_comparison_14/tasks.json), with the same permitted material and four prespecified repeats. The two historical arms used Qwen3.8-27B. All three had 900 seconds per run. Codex used its native response and output budgets. It recorded 10–24 responses per run, with three runs above 16. These results compare complete systems on two company pairs.

The table shows whether each report passed the combined content-and-output measure. Cross-source comparison, period and measurement interpretation, and explanatory depth were assessed separately. The frozen extractor scored Codex 2/8 on first attempts and 3/12 overall. It missed values with a USD prefix, typographic apostrophes in Lowe’s, and answers in an explicitly labelled Result column following a formula. Checking those formats across all 36 reports gave 7/8 and 9/12 for Codex, with identical scores for both historical systems. See the [item-level extraction changes](format_audit.json).

| Task | Attempt | Frozen extraction | Format-checked | Report |
| --- | ---: | --- | --- | --- |
| servicenow_intuit_brief | 1 | Fail | Pass | [Read](runs/servicenow_intuit_brief_codex_sol56_1/evaluated_report.md) |
| servicenow_intuit_standard | 1 | Fail | Fail | [Read](runs/servicenow_intuit_standard_codex_sol56_1/evaluated_report.md) |
| servicenow_intuit_standard | 2 | Fail | Fail | [Read](runs/servicenow_intuit_standard_codex_sol56_2/evaluated_report.md) |
| servicenow_intuit_detailed | 1 | Pass | Pass | [Read](runs/servicenow_intuit_detailed_codex_sol56_1/evaluated_report.md) |
| servicenow_intuit_missing | 1 | Pass | Pass | [Read](runs/servicenow_intuit_missing_codex_sol56_1/evaluated_report.md) |
| servicenow_intuit_missing | 2 | Fail | Fail | [Read](runs/servicenow_intuit_missing_codex_sol56_2/evaluated_report.md) |
| homedepot_lowes_brief | 1 | Fail | Pass | [Read](runs/homedepot_lowes_brief_codex_sol56_1/evaluated_report.md) |
| homedepot_lowes_standard | 1 | Fail | Pass | [Read](runs/homedepot_lowes_standard_codex_sol56_1/evaluated_report.md) |
| homedepot_lowes_standard | 2 | Fail | Pass | [Read](runs/homedepot_lowes_standard_codex_sol56_2/evaluated_report.md) |
| homedepot_lowes_detailed | 1 | Fail | Pass | [Read](runs/homedepot_lowes_detailed_codex_sol56_1/evaluated_report.md) |
| homedepot_lowes_missing | 1 | Fail | Pass | [Read](runs/homedepot_lowes_missing_codex_sol56_1/evaluated_report.md) |
| homedepot_lowes_missing | 2 | Pass | Pass | [Read](runs/homedepot_lowes_missing_codex_sol56_2/evaluated_report.md) |

All three remaining failures concern ServiceNow H2 revenue. The task asks for the sum of the displayed quarterly amounts, 2.80 + 2.96 = 5.76 billion USD. Both standard attempts and the second missing-source attempt summed the unrounded amounts first and reported 5.75.

[Run-level decisions](decisions.json) · [Generation protocol](protocol.json) · [Three-system comparison](comparison_results.csv)

The [frozen item-level scores](final_results.json), [initial anonymous model assessments](judge_results.json) and [source-review notes](review_notes.json) document how each decision was reached. The source review was AI-assisted. The [generation script](generate.py) and [input fingerprints](input_hashes.json) identify the archived run configuration and the original Hermes input files reused by Codex. See the [input restoration guide](../README.md#rebuild-the-original-inputs) for the source material.

From the repository root, run `python3 scripts/verify_codex_reference.py` to apply the recorded format corrections to the frozen scores, check the quoted report lines and reproduce the comparison offline.
