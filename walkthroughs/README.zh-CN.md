# Report Studio 与实验复现录像

[English](README.md)

**[观看原版英文 Report Studio 生成一份报告（42 秒）](live-generation.mp4)**。录像从空白工作区开始，依次展示上传、提交、模型生成、引用和质量检查。11.6 秒的生成过程按原速保留。所有视频均为无声、无字幕录屏。

跟做时选择 **Documents**，将 [SEC 快照](../artifacts/runs/20261020T103950535182Z/financial_response_001.txt) 以 `nvidia_sec_assets.txt` 为文件名上传，按[保存的请求](generation-example/request.json)填写任务与写作设置，点击 **Generate report**。本次使用 Qwen3.8-27B，生成 351 词的简报并引用一份来源。可对照[新报告](generation-example/report.md)、[自动检查](generation-example/audit.json)和[运行记录](generation-example/run-record.json)。这次新增演示在论文结果表之外单独记录。

| 录像 | 画面内容 | 对照材料 |
| --- | --- | --- |
| [现场生成](live-generation.mp4) | 提交一个任务，观察实际生成、报告、来源及检查。 | [输入与输出](generation-example) |
| [Report Studio 历史示例](00-report-studio.mp4) | 配置任务与来源模式。打开保存的 NVIDIA 简报，查看 SEC 证据、质量检查和运行活动。 | [原版界面](../src/report_ui/index.html) · [服务器](../src/report_server.py) · [历史运行](../artifacts/runs/20261020T103950535182Z) |
| [论文主对照](01-main.mp4) | 恢复 8 份财报文本、4 个证据包和 24 份评审请求。核对报告哈希、综合通过数与叙述一致性，定位 ServiceNow 半年收入原文。 | [结果表](../results/main_results.csv) · [逐次报告与评分](../replication/heldout_comparison_14/README.md) |
| [Codex 补充实验](02-codex.mp4) | 核验补充比较，查看含 USD 前缀的原判及改判，再打开报告中写成 5.75 的原文。 | [Codex 实验归档](../replication/codex_sol56_01/README.md) |
| [来源实验](03-sources.mp4) | 核验辅助实验记录，查看来源组合、网页期间筛选、SEC 候选范围和全文访问的分组结果，对应表 6.3–6.6。 | [第六章实验索引](../replication/README.md#chapter-6-evidence) |
| [写作、计算与交付](04-checks.mp4) | 查看写作设置、计算校验、计算器、同一报告历次稿件检查，以及 11 个可靠性场景的预期与实际结果，对应表 6.7–6.10 和第 6.4 节。 | [候选稿检查](../replication/heldout_comparison_14/runs/servicenow_intuit_standard_report_system_1/validation_checks.json) · [可靠性场景](../replication/terminal_reliability_02/results.json) |

## 打开原系统

在仓库根目录执行以下命令，再打开 [Report Studio](http://127.0.0.1:8767)。

```sh
python3.12 src/report_server.py --port 8767
```

点击 **Open saved example** 可查看历史 NVIDIA 开发运行。显示稿、原始报告、检查结果和 SEC 摘录均来自这次运行。公开清单保留界面显示的指标和版本哈希，事件列表保留类型、时间和工具名。此开发示例与论文双组主对照的 24 份报告单独记录。查看示例无需调用模型，重新生成需要配置兼容运行时和模型服务。[项目说明](../README.zh-CN.md)

## 复算视频中的实验

```sh
python3 scripts/verify_results.py --check-manifest
python3 scripts/verify_codex_reference.py
python3 scripts/verify_studies.py
```

终端录屏使用[冻结的公开数据](https://github.com/ISAACA-Z/llm-report-generator/tree/a876d45486a103c02eca2e636d4cc76b7cf0ffa9)。命令核验 24 份主对照报告、12 份 Codex 报告、240 条辅助实验记录和 11 个可靠性场景，输入包括此前生成的报告和保存的评审记录。第一段终端录像使用的发行方文件见[输入恢复说明](../replication/README.md#rebuild-the-original-inputs)。

## 重新录制

准备 Python 3.12、Playwright 使用的 Chromium、带 libx264 的 FFmpeg，以及 `ttyd`、`jq`、`column` 和 Bash。在 macOS 或 Linux 的仓库根目录执行下列命令。录制脚本在本机回环地址启动服务，使用独立浏览器，并在输出目录保存只有视频轨的 H.264 MP4。

```sh
python3.12 -m venv .venv-record
. .venv-record/bin/activate
python -m pip install playwright==1.63.0 pypdf==6.21.1
python -m playwright install chromium
for clip in 00-report-studio 01-main 02-codex 03-sources 04-checks; do
  python walkthroughs/record.py "$clip" --output ../new-recordings
done
```

用 `--root` 可指定另一份检出的冻结数据。在主对照录像中，加 `--originals /path/to/originals` 可从本地发行方原件恢复输入；默认由恢复脚本从发行方下载。应用录像在独立的 Report Studio 副本中打开历史示例。[录制脚本](record.py)

如需重新录制现场生成，在干净的仓库副本中配置已获授权的运行时、模型及嵌入服务，启动 Report Studio。随后在录制环境执行下面的命令，输出目录应为新目录。脚本通过原版界面提交一次真实任务，并录下完整等待过程。单独的终端录像用于离线核验已发表的实验记录。

```sh
python walkthroughs/record_generation.py --port 8767 --output ../new-live-recording
```

较早的一次尝试上传了 ServiceNow 和 Intuit 的四份材料，在产出报告前达到 UI 请求预算。两次尝试均有[运行记录](generation-example/run-record.json)。
