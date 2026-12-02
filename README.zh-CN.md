# 基于大语言模型的报告生成系统

[观看原版英文 Report Studio 现场生成一份报告（42 秒）](walkthroughs/live-generation.mp4)

按任务查看 24 份主实验报告、评分理由和改判记录，恢复原始实验输入，并按论文第六章的表号查阅各辅助实验。 [论文实验数据与复现指南](replication/README.md)

[English README](README.md) · [演示输入与操作说明](walkthroughs/README.zh-CN.md)

本仓库收录一项硕士论文研究的项目源码和已记录的实验结果。系统结合上传文档、网页和 API 证据，按指定结构、风格和详略生成英文报告，记录引文、核验有证据支撑的计算，并提供本地界面供查阅和导出报告。

## 核验已记录的实验结果

核验脚本只需 Python 3 标准库。它会检查仓库文件的哈希，并根据已保存的评审记录复算主结果表。

```sh
python3 scripts/verify_results.py --check-manifest
python3 scripts/verify_codex_reference.py
```

各项实验共使用 24 家公司的 64 份季度公告，其中 4 家公司的 8 份公告用于留出对照。报告系统与原生 Hermes 使用同一 Qwen3.8-27B 部署，两组在每项任务中获得相同的可用原文。内容与输出综合指标的首次通过数分别为 **8/8** 和 **3/8**。计入每组预设的 4 次重复运行后，结果分别为 **12/12** 和 **4/12**。跨来源比较、期间与计量口径解释、解释深度分别评分。

补充实验让 Codex CLI 搭配 GPT-5.6 Sol 完成同一批任务，使用相同的可用材料。三组均按相同方法复核了等价的数值写法。除首次运行一行外，各项均计入预定重复。600 词上限适用于每组的 6 份限长报告。

| 指标 | 报告系统 + Qwen | Hermes + Qwen | Codex + GPT-5.6 Sol |
| --- | ---: | ---: | ---: |
| 综合通过，8 个任务首次运行 | 8/8 | 3/8 | 7/8 |
| 综合通过，含 4 次预定重复 | 12/12 | 4/12 | 9/12 |
| 季度金额及对应来源正确，含重复 | 44/44 | 44/44 | 44/44 |
| 按展示值计算下半年收入，或正确披露无法计算 | 24/24 | 18/24 | 21/24 |
| 环比结果与按原始金额计算的参考值一致，或正确披露无法计算 | 24/24 | 24/24 | 24/24 |
| 满足 600 词上限 | 6/6 | 1/6 | 6/6 |

这批任务涉及两对公司。Codex 使用了不同的模型和原生调用预算，只作为整套系统的参考。指定业务主题的覆盖情况仍由匿名模型评审并对照来源核查。逐份报告可查看冻结脚本原分和格式复核结果。[Codex 实验明细](replication/codex_sol56_01/README.md) · [含叙述一致性指标的原始双组表](results/main_results.csv) · [补充三组表](replication/codex_sol56_01/comparison_results.csv) · [复现说明](REPRODUCE.md)

## 仓库内容

| 路径 | 内容 |
| --- | --- |
| `src/` | 报告任务、证据检索、引文、计算、检查和本地界面 |
| `configs/` 和 `.env.example` | 请求与环境配置样例 |
| `experiments/` 和 `analysis/` | 实验运行、分析及论文构建脚本 |
| `tests/` | 工程回归测试和合成夹具 |
| `results/` | 主对照逐项评审、汇总表和来源清单 |

## 接入获授权的运行时

报告生成需要 Python 3.12、兼容且已获授权的 AutoResearch 运行时，以及配置好的模型服务。该运行时提供 `autoresearch_agent_core`、`autoresearch_agent_langchain` 和 `autoresearch_frontier_finance`。

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-runtime.lock.txt
.venv/bin/python -m pip install --no-deps -e /path/to/authorised-runtime
cp .env.example .env.local
# 在 .env.local 中配置自己的模型服务及凭据引用。
.venv/bin/python src/report_server.py --port 8767
```

本地界面地址为 `http://127.0.0.1:8767`。历史模型名称对应论文实验使用的部署。重跑历史实验还需要对应的冻结输入和源码快照。详见[公开范围](RELEASE_REVIEW.md)。

## 许可证

本仓库公开源码供查阅，作者暂未授予开源许可证。依赖及复用信息见 [NOTICE.md](NOTICE.md)。
