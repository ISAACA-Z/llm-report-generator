# 实验复现录像 · Experiment walkthroughs

从下表选择 MP4。每段有中文屏幕讲解、鼠标跟随高亮和可暂停阅读的结果表。读者可以用右栏中的文件核对画面，或在仓库根目录运行命令。录制所用的[实验数据版本](https://github.com/ISAACA-Z/llm-report-generator/tree/a876d45486a103c02eca2e636d4cc76b7cf0ffa9)固定于 2026-12-02。

| 视频 | 跟着看什么 | 复核入口 |
| --- | --- | --- |
| [01 · 复现论文主对照](01-main.mp4) | 恢复 8 份财报文本、4 个材料包和 24 份评审请求。复算双组通过数，查看重大叙述矛盾指标，按设置分组，定位报告中的 5.76。 | [输入恢复说明](../replication/README.md#rebuild-the-original-inputs) · [双组原表](../results/main_results.csv) · [逐次报告](../replication/heldout_comparison_14/README.md) |
| [02 · 检查 Codex 补充实验](02-codex.mp4) | 复算三组结果，查看被 USD 前缀影响的评分，再看一份复核后仍未通过的报告。 | [Codex 任务与报告](../replication/codex_sol56_01/README.md) · [逐项改判](../replication/codex_sol56_01/format_audit.json) |
| [03 · 来源如何影响报告](03-sources.mp4) | 表 6.3 到 6.6。逐组复算来源组合、网页期间筛选、SEC 候选范围和财报原文访问，并查看每项实验的一次运行。 | [来源组合](../replication/hybrid_02) · [网页筛选](../replication/web_period_01) · [SEC 候选](../replication/financial_period_01) · [原文访问](../replication/full_original_02) |
| [04 · 写作、计算与交付](04-checks.mp4) | 表 6.7 到 6.10 和第 6.4 节。对照写作篇幅、计算校验、独立计算器，追踪同一报告的四次修订检查，核对 11 个可靠性场景。 | [写作设置](../replication/customization_01) · [计算校验](../replication/main_comparison_01) · [计算器](../replication/calculation_01) · [候选稿记录](../replication/heldout_comparison_14/runs/servicenow_intuit_standard_report_system_1/validation_checks.json) · [可靠性](../replication/terminal_reliability_02/results.json) |

**What runs on screen.** The browser launches the public Python verification scripts and displays selected fields from their actual output. Other views read saved reports, decisions and draft checks from the same checkout. The first video restores source texts and judge inputs from local copies of the original issuer documents. Model generation and model judging took place during the archived experiments. The four silent recordings use Chinese on-screen explanations and show the commands, filenames and metric values.

## 自己复算

```sh
python3 scripts/verify_results.py --check-manifest
python3 scripts/verify_codex_reference.py
python3 scripts/verify_studies.py
```

前两条分别核对 24 份主对照报告和包含 12 份 Codex 报告的补充比较。第三条核对 240 条辅助实验记录及 11 个受控场景。视频选择代表性运行展示逐项判定。例如，可对照 [表 6.4 的逐次判定](../replication/web_period_01/decisions.json)和[该次报告](../replication/web_period_01/runs/alphabet_off_1/raw_report.md)，检查首季收入及其引用。其余运行可从[论文表号索引](../replication/README.md#chapter-6-evidence)进入，使用同一个 `run_id` 对照 `decisions.json` 和报告。

## 重录视频

录屏使用 [Playwright](https://github.com/microsoft/playwright) 驱动本地 Chromium，使用 [FFmpeg](https://github.com/FFmpeg/FFmpeg) 编码 H.264 MP4。将带有 libx264 编码器的 FFmpeg 放在 PATH 中。以下命令适用于 macOS 和 Linux，从仓库根目录运行。录制时使用 Python 3.12。

```sh
python3.12 -m venv .venv-record
. .venv-record/bin/activate
python -m pip install playwright==1.63.0 pypdf==6.21.1
python -m playwright install chromium
python walkthroughs/record.py 01-main --output ../new-recordings
python walkthroughs/record.py 02-codex --output ../new-recordings
python walkthroughs/record.py 03-sources --output ../new-recordings
python walkthroughs/record.py 04-checks --output ../new-recordings
```

第一段默认从发行方下载原件。已有原件时，给第一条录制命令加 `--originals /path/to/originals`，目录结构见[恢复说明](../replication/README.md#rebuild-the-original-inputs)。`--root` 可以指向单独检出的实验数据版本。为便于阅读，长路径以仓库相对位置显示，临时输入和输出目录分别简写为 `originals` 和 `restored-inputs`。浏览界面和录制动作分别保存在 [viewer.html](viewer.html) 和 [record.py](record.py)。
