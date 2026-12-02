# Reproduce and verify the dissertation results

[Experimental design, report browser, source restoration and Chapter 6 table index](replication/README.md)

Run from the repository root with Python 3.9 or later.

```sh
python3 scripts/verify_results.py --check-manifest --output /tmp/main_results.csv
python3 scripts/verify_studies.py
```

Both commands run offline. The main verifier compares the original report hashes, individual scoring records, compact decisions and expected counts. The main comparison's required-content-and-constraints pass is the conjunction of the recorded `combined_completion`, every `derived[].supported_calculation` and every `growth[].passed`. The older `final_summary.json` contains a narrower counter. The full measure gives 8/8 versus 3/8 in first runs, and 12/12 versus 4/12 including prespecified repeats. Read [the paired outputs and judgements](replication/heldout_comparison_14/README.md) to assess the reason for each outcome.

To inspect the exact evidence supplied for generation and anonymous evaluation, follow [the source restoration instructions](replication/README.md#rebuild-the-original-inputs). Generating new outputs requires the recorded model service, the matching baseline and a compatible authorised runtime. A new model run may give a different report. Store any new outputs separately from the published observations.
