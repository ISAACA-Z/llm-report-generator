# Report Studio 现场生成演示

[English](README.md)

**[观看原版英文 Report Studio 生成一份报告（42 秒）](live-generation.mp4)**。录像从空白工作区开始，依次展示上传、提交、模型生成、引用和质量检查。11.6 秒的生成过程按原速保留。录像无声、无字幕。

跟做时选择 **Documents**，将 [SEC 快照](../artifacts/runs/20261020T103950535182Z/financial_response_001.txt) 以 `nvidia_sec_assets.txt` 为文件名上传，按[保存的请求](generation-example/request.json)填写任务与写作设置，点击 **Generate report**。本次使用 Qwen3.8-27B，生成 351 词的简报并引用一份来源。可对照[新报告](generation-example/report.md)、[自动检查](generation-example/audit.json)和[运行记录](generation-example/run-record.json)。这次新增演示在论文结果表之外单独记录。

## 在本机跟做

按[项目说明](../README.zh-CN.md)配置运行时、模型与嵌入服务，然后在仓库根目录启动 Report Studio。

```sh
python3.12 src/report_server.py --port 8767
```

打开 http://127.0.0.1:8767，按上面的请求生成一份新报告。若要重新录制，在一个没有已有任务的工作区启动服务，准备带 libx264 的 FFmpeg，然后在另一终端运行以下命令，指定新的输出目录。

```sh
python3.12 -m venv .venv-record
. .venv-record/bin/activate
python -m pip install playwright==1.63.0
python -m playwright install chromium
python walkthroughs/record_generation.py --port 8767 --output ../new-live-recording
```

复算论文各组实验的命令见[复现指南](../REPRODUCE.md)。
