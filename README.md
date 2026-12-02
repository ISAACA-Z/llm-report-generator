# LLM-Based Report Generator

[Watch a report being generated in the original English Report Studio (42 seconds)](walkthroughs/live-generation.mp4)

Browse the 24 main reports and their scores, reconstruct the original evidence and judge inputs, and inspect the supporting results for each Chapter 6 table. [Dissertation replication data](replication/README.md)

[中文说明](README.zh-CN.md) · [Demo inputs and instructions](walkthroughs/README.md)

This repository contains the project source and recorded evaluation results for an MSc dissertation. The system uses uploaded documents and web or API evidence to generate English reports with configurable structure, style and depth. It records citations, validates supported calculations and provides a local interface for inspecting and exporting reports.

## Verify the recorded results

The verification script uses the Python 3 standard library. It checks the repository’s file hashes and rebuilds the main results table from saved evaluation decisions.

```sh
python3 scripts/verify_results.py --check-manifest
python3 scripts/verify_codex_reference.py
```

The studies draw on 64 quarterly releases from 24 companies. The held-out comparison uses eight releases from four of those companies. The report generator and native Hermes received the same available source texts and used the same Qwen3.8-27B deployment. On the combined content-and-output measure, the generator passed **8/8** first attempts and Hermes passed **3/8**. Including four prespecified repeats per system gives **12/12** and **4/12**. Cross-source comparison, period and measurement interpretation, and explanatory depth were scored separately.

The Codex CLI reference arm used GPT-5.6 Sol on the same tasks and sources. Equivalent numeric formats were checked across all three systems. All rows except the first include the prespecified repeats. Six reports per system had a 600-word limit.

| Metric | Report generator + Qwen | Hermes + Qwen | Codex + GPT-5.6 Sol |
| --- | ---: | ---: | ---: |
| Combined content-and-output measure, first attempt on each of 8 tasks | 8/8 | 3/8 | 7/8 |
| Combined content-and-output measure, including 4 prespecified repeats | 12/12 | 4/12 | 9/12 |
| Quarterly revenue and corresponding source correct | 44/44 | 44/44 | 44/44 |
| H2 revenue summed from displayed values, or correctly reported as unavailable | 24/24 | 18/24 | 21/24 |
| Quarter-on-quarter change matches the reference from unrounded amounts, or is correctly reported as unavailable | 24/24 | 24/24 | 24/24 |
| Reports within the requested 600-word limit | 6/6 | 1/6 | 6/6 |

The companies form two pairs. Codex used a different model and native response budget. Business-topic coverage used an anonymised model judge and source review. The frozen extractor and the format audit are both documented. [Codex reports and scoring](replication/codex_sol56_01/README.md) · [Original two-system results, including narrative consistency](results/main_results.csv) · [Supplementary three-system table](replication/codex_sol56_01/comparison_results.csv) · [Reproduction notes](REPRODUCE.md)

## Repository layout

| Path | Contents |
| --- | --- |
| `src/` | Report requests, evidence retrieval, citations, calculations, checks and local UI |
| `configs/` and `.env.example` | Example requests and environment configuration |
| `experiments/` and `analysis/` | Study runners, analysis scripts and manuscript-building programs |
| `tests/` | Engineering regression tests and synthetic fixtures |
| `results/` | Main comparison decisions, summary tables and source inventory |

## Run with an authorised runtime

Generating reports requires Python 3.12, authorised access to a compatible AutoResearch runtime and a configured model provider. The runtime includes the `autoresearch_agent_core`, `autoresearch_agent_langchain` and `autoresearch_frontier_finance` packages.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-runtime.lock.txt
.venv/bin/python -m pip install --no-deps -e /path/to/authorised-runtime
cp .env.example .env.local
# Configure your provider and private credential references in .env.local.
.venv/bin/python src/report_server.py --port 8767
```

The local interface is available at `http://127.0.0.1:8767`. Historical model names identify the deployments used in the study. Re-running historical experiments requires their frozen inputs and source snapshots. See the [publication scope](RELEASE_REVIEW.md).

## Licence

The source is publicly available for inspection. The author has not granted an open-source licence. See [NOTICE.md](NOTICE.md) for dependency and reuse information.
