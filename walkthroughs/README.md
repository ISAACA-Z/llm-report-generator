# Report Studio and experiment recordings

[简体中文](README.zh-CN.md)

**[Watch one report being generated in Report Studio (42 seconds)](live-generation.mp4).** The recording starts with an empty English workspace and follows a real submission through upload, generation, citation inspection and quality checks. The 11.6-second generation interval plays in full. All recordings are silent and subtitle-free.

To follow along, select **Documents**, upload the [SEC snapshot](../artifacts/runs/20261020T103950535182Z/financial_response_001.txt) as `nvidia_sec_assets.txt`, and enter the task and settings from the [saved request](generation-example/request.json). Select **Generate report**. This run used Qwen3.8-27B and produced a 351-word briefing with one cited source. Compare the [new report](generation-example/report.md), [automatic checks](generation-example/audit.json) and [run record](generation-example/run-record.json). The recorded example is a new demonstration, outside the thesis results tables.

| Recording | What appears on screen | Source |
| --- | --- | --- |
| [Live generation](live-generation.mp4) | Submit one task and follow the actual generation, report, source and checks. | [Inputs and output](generation-example) |
| [Saved example in Report Studio](00-report-studio.mp4) | Configure a task and source mode. Open the saved NVIDIA briefing, inspect its SEC evidence, and view the recorded quality checks and activity. | [Application](../src/report_ui/index.html) · [Server](../src/report_server.py) · [Saved run](../artifacts/runs/20261020T103950535182Z) |
| [Main comparison](01-main.mp4) | Restore eight issuer texts, four evidence packets and 24 judge requests. Verify report hashes, compare completion and narrative consistency, and locate the reported ServiceNow H2 revenue. | [Results table](../results/main_results.csv) · [Reports and scores](../replication/heldout_comparison_14/README.md) |
| [Codex reference study](02-codex.mp4) | Verify the supplementary comparison, inspect the original and corrected USD-prefix decisions, and open the report line that gives 5.75. | [Codex archive](../replication/codex_sol56_01/README.md) |
| [Source experiments](03-sources.mp4) | Verify the supporting runs and inspect group results for source combinations, web period filtering, SEC candidate limits and full-document access (Tables 6.3–6.6). | [Chapter 6 evidence index](../replication/README.md#chapter-6-evidence) |
| [Writing, calculation and delivery](04-checks.mp4) | Inspect writing settings, calculation validation, calculator use, successive draft checks and the expected and observed outcomes for 11 reliability cases (Tables 6.7–6.10 and Section 6.4). | [Draft checks](../replication/heldout_comparison_14/runs/servicenow_intuit_standard_report_system_1/validation_checks.json) · [Reliability cases](../replication/terminal_reliability_02/results.json) |

## Open the application

From the repository root, run the following command and open [Report Studio](http://127.0.0.1:8767).

```sh
python3.12 src/report_server.py --port 8767
```

Select **Open saved example** to view the historical NVIDIA development run. Its displayed report, original raw report, audit and SEC excerpt come from that run. The public manifest retains the displayed metrics and version hashes. The event list retains event types, times and tool names. This example is separate from the 24 reports in the thesis comparison. Viewing it requires no model calls. Fresh generation requires the runtime and model configuration described in the [project README](../README.md#run-with-an-authorised-runtime).

## Reproduce the recorded checks

```sh
python3 scripts/verify_results.py --check-manifest
python3 scripts/verify_codex_reference.py
python3 scripts/verify_studies.py
```

The terminal recordings use the [frozen public dataset](https://github.com/ISAACA-Z/llm-report-generator/tree/a876d45486a103c02eca2e636d4cc76b7cf0ffa9). The commands check 24 main reports, the 12 supplementary Codex reports, 240 supporting run records and 11 reliability scenarios. Their inputs include previously generated reports and saved judgments. See the [input restoration guide](../replication/README.md#rebuild-the-original-inputs) for the issuer files used in the first terminal recording.

## Record the screens again

Use Python 3.12, Chromium through Playwright, FFmpeg with libx264, and the command-line tools `ttyd`, `jq`, `column` and Bash. Run from the repository root on macOS or Linux. The recorder starts local services on loopback, opens an isolated browser, and saves video-only H.264 MP4 files to the output directory.

```sh
python3.12 -m venv .venv-record
. .venv-record/bin/activate
python -m pip install playwright==1.63.0 pypdf==6.21.1
python -m playwright install chromium
for clip in 00-report-studio 01-main 02-codex 03-sources 04-checks; do
  python walkthroughs/record.py "$clip" --output ../new-recordings
done
```

Use `--root` to point the terminal commands at a separate checkout of the frozen data. For the main comparison, `--originals /path/to/originals` uses local issuer files. By default the restoration script retrieves them from the issuers. The application recording opens the saved example in an isolated copy of Report Studio. [Recording script](record.py)

To record a new live submission, start a fresh checkout of Report Studio with your authorised runtime, model and embedding configuration. From your recording environment run the command below. It submits one task, uses the original UI and keeps the full waiting interval. The output path must be new. The separate terminal recordings verify the existing study results offline.

```sh
python walkthroughs/record_generation.py --port 8767 --output ../new-live-recording
```

An earlier four-document ServiceNow–Intuit demonstration reached the UI request budget before it delivered a report. Both attempts are identified in the [run record](generation-example/run-record.json).
