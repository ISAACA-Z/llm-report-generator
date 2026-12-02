# Reproduce and verify the dissertation results

[Experimental design, report browser, source restoration and Chapter 6 table index](replication/README.md) · [Watch the recorded verification and evidence walkthroughs](walkthroughs/README.md)

Run from the repository root with Python 3.9 or later.

```sh
python3 scripts/verify_results.py --check-manifest --output /tmp/main_results.csv
python3 scripts/verify_codex_reference.py --output /tmp/codex_comparison.csv
python3 scripts/verify_studies.py
```

All three commands run offline. The main verifier compares the original report hashes, individual scoring records, compact decisions and expected counts. The main comparison's required-content-and-constraints pass is the conjunction of the recorded `combined_completion`, every `derived[].supported_calculation` and every `growth[].passed`. The older `final_summary.json` contains a narrower counter. The full measure gives 8/8 versus 3/8 in first runs, and 12/12 versus 4/12 including prespecified repeats. Read [the paired outputs and judgements](replication/heldout_comparison_14/README.md) to assess the reason for each outcome.

The supplementary verifier replays the recorded format corrections against the frozen scores, checks their quoted lines in the reports, verifies the 12 Codex report hashes and aggregates their audited decisions. The later reference arm met the full requirements in 7/8 and 9/12 runs. The original extractor gave 2/8 and 3/12. Both sets of decisions and the numeric-format corrections are available in the [Codex reference data](replication/codex_sol56_01/README.md). The models and per-response budgets differed between the main and reference experiments.

To inspect the exact evidence supplied for generation and anonymous evaluation, follow [the source restoration instructions](replication/README.md#rebuild-the-original-inputs). Generating new outputs requires the recorded model service, the matching baseline and a compatible authorised runtime. A new model run may give a different report. Store any new outputs separately from the published observations.
