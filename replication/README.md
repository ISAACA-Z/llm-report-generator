# Dissertation replication data · 论文实验数据

[逐次查看主对照的报告和评分 / Browse the 24 main reports and their scores](heldout_comparison_14/README.md) · [Report Studio demo](../walkthroughs/README.md) · [中文演示说明](../walkthroughs/README.zh-CN.md)

主对照取自 4 家公司的 8 份季度财报。两个系统收到相同的任务和相同的可用原文。8 个不同任务覆盖两对公司及四种写作或材料条件。每组另外重复 4 次预先选定的任务，两组合计 24 次。全部实验累计使用的 24 家公司的 64 份材料列在[跨实验来源清单](../results/source_inventory.json)中。

## 从一份报告核查主结果

以 ServiceNow 与 Intuit 的简报任务为例。打开 [Hermes 的报告](heldout_comparison_14/runs/servicenow_intuit_brief_hermes_agent_1/evaluated_report.md)和[该次运行的评分及评审理由](heldout_comparison_14/runs/servicenow_intuit_brief_hermes_agent_1/scoring.json)，再查看[同一任务中报告系统的输出](heldout_comparison_14/runs/servicenow_intuit_brief_report_system_1/evaluated_report.md)。ServiceNow 两季原始收入为 2,797 和 2,957 百万美元。任务要求半年合计用展示值相加，即 2.80 + 2.96 = 5.76 十亿美元；环比增长的参考值为 5.7%。原始金额与展示金额算出的增长率保留一位小数后均为 5.7%。半年合计可以区分这两种算法。

- [冻结的任务设计](heldout_comparison_14/protocol.json) 和 [8 份完整任务](heldout_comparison_14/tasks.json)给出了共同提示、来源条件、输出要求与计算口径。生成时向模型提供的是 `common_input` 和相应材料。任务文件里的 `expected`、`growth` 和 `highlights` 供评价使用。
- [来源与指纹](heldout_comparison_14/source_records.json)、[财报数值与证据行](heldout_comparison_14/source_gold.json)和[各报告的引用对应表](heldout_comparison_14/citation_map.json)用于找到每个数值的原始出处。每份报告的引用编号在该报告内解释。
- 每次运行的 `scoring.json` 汇集初次匿名 AI 评审、最终逐项评分及后续改判理由。[评审提示与标准](heldout_comparison_14/judge_rubric.json)、[数字解析纠正](heldout_comparison_14/numeric_extraction_audit.json)及[逐份正文复核](heldout_comparison_14/symmetric_source_audit.json)保留了这三个步骤各自的证据。正文复核同样由 AI 协助完成。
- 首次 8 项任务和计入重复的 12 次运行分别汇总。正文是否存在重大矛盾单独计分。[首次与重复结果](heldout_comparison_14/heldout_summary.json)

[Codex 补充实验的 12 份报告、原始评分和格式复核](codex_sol56_01/README.md) · [三组对照结果](codex_sol56_01/comparison_results.csv)

## Offline verification

From the repository root, run the following commands using Python 3.9 or later.

```sh
python3 scripts/verify_results.py --check-manifest --output /tmp/main_results.csv
python3 scripts/verify_studies.py
python3 scripts/verify_codex_reference.py
```

The first command checks the package manifest, verifies all 24 evaluated reports against their original hashes, and recomputes the main counts from the individual adjudicated records. The second checks the planned populations, report hashes and group metrics for 240 supporting study records, plus 11 fault-injection outcomes. A planned record can contain an empty report after failed delivery. The third command verifies the 12 Codex reports and rebuilds the supplementary comparison. Counts across studies do not imply independent observations.

## Rebuild the original inputs

The main comparison used seven issuer PDFs and one issuer-distributed HTML release. Run the following from the repository root in a virtual environment. Choose a new output path.

```sh
python3 -m venv .venv-sources
.venv-sources/bin/python -m pip install pypdf==6.21.1
.venv-sources/bin/python scripts/restore_study_inputs.py ../restored-study-inputs
```

The script fetches publisher copies, extracts text, and reconstructs the four complete or missing-material packets and all 24 judge requests. It verifies the text and packet hashes against the experiment. To use local originals, add `--from-dir /path/to/originals` containing one `SOURCE_ID/original.pdf` or `SOURCE_ID/original.html` per source. The script records each downloaded file's actual hash in `restoration.json`. On the release check, three publisher files had different raw bytes from the archive (Home Depot Q3 and Intuit Q3/Q4). All eight extracted texts, all four generation packets and all 24 judge requests matched their historical hashes. A changed text stops restoration before the output is accepted.

The main tasks retain their historical `evidence_path`. Its basename identifies the file in the restored `evidence/` directory. For a fresh generation study, use each task's `common_input`, its corresponding evidence packet, the native Hermes commit and the per-arm budgets in the protocol. The original orchestration is in [heldout_report_comparison.py](../experiments/heldout_report_comparison.py). Running either model anew requires the matching model service and the report system requires a separately authorised AutoResearch runtime. The historical runner also checks its original source-tree and input fingerprints. The public checkout includes portability edits. Offline verification and input restoration can run independently of those services.

## Chapter 6 evidence

The shared-planning experiment used 32 quarterly releases for its four-quarter tasks. Each configuration produced 16 reports, with four quarterly revenues per report. Both configurations correctly reported all 64 quarterly revenue observations. Of the 64 derived results, 57 were correct with planning alone and 64 with the calculator and its instructions. In the separate calculation-and-validation experiment, 8/16 reports passed all scored checks with the mechanisms disabled and 16/16 with them enabled.

| Thesis result | Protocol and individual observations | Recorded result |
|---|---|---|
| Tables 6.1, 6.2, E.1 · same-model comparison | [Design](heldout_comparison_14/protocol.json) · [paired reports and scores](heldout_comparison_14/README.md) | [Run-level scores](heldout_comparison_14/final_results.json) · [first and repeated runs](heldout_comparison_14/heldout_summary.json) |
| Table 6.3 · upload and web source conditions | [Design](hybrid_02/protocol.json) · [64 records](hybrid_02/decisions.json) | [Group results](hybrid_02/summary.json) |
| Table 6.4 · web-period filtering | [Design](web_period_01/protocol.json) · [16 records](web_period_01/decisions.json) | [Group results](web_period_01/summary.json) |
| Table 6.5 · SEC candidate limits and filtering | [Design](financial_period_01/protocol.json) · [24 records](financial_period_01/decisions.json) | [Group results](financial_period_01/summary.json) |
| Table 6.6 · source access | [Design](full_original_02/protocol.json) · [24 records](full_original_02/decisions.json) | [Group results](full_original_02/summary.json) |
| Table 6.7 · writing settings | [Design](customization_01/protocol.json) · [16 records](customization_01/decisions.json) · [qualitative review](customization_01/narrative_review.json) | [Group results](customization_01/summary.json) |
| Table 6.8 · calculation and validation | [Design](main_comparison_01/protocol.json) · [32 records](main_comparison_01/decisions.json) | [Group results](main_comparison_01/results.json) |
| Section 6.4 · separate calculator comparison | [Design](calculation_01/protocol.json) · [64 records](calculation_01/decisions.json) | [Group results](calculation_01/summary.json) |
| Table 6.9 · revision after feedback | [Candidates and checks from the cited run](heldout_comparison_14/runs/servicenow_intuit_standard_report_system_1) | [Final evaluated report](heldout_comparison_14/runs/servicenow_intuit_standard_report_system_1/evaluated_report.md) |
| Table 6.10 · controlled reliability cases | [Scenario design](terminal_reliability_02/protocol.json) | [11 expected and observed outcomes](terminal_reliability_02/results.json) |

For the seven supporting report studies, open the study's `tasks_with_gold.json` to read task definitions and reference answers. Look up the same `run_id` in `decisions.json`, `citation_map.json` and `runs/<run_id>/raw_report.md`. These folders expose the reports, evaluated items and source identities. The automatic reconstruction of publisher inputs above covers the main comparison. The supporting studies also used historical search or API responses and selected excerpts. Their private replay caches and the third-party full texts are excluded. Source hashes and original paths inside provenance records identify historical files. Public protocol metadata uses a filename for the source archive, and local parent directories have been removed from the SEC reference and reliability fixture configuration paths.
