# Report Studio generation demo

[简体中文](README.zh-CN.md)

**[Watch one report being generated in Report Studio (42 seconds)](live-generation.mp4).** The recording starts with an empty English workspace and follows a real submission through upload, generation, citation inspection and quality checks. The 11.6-second generation interval plays in full. The video is silent and has no subtitles.

To follow along, select **Documents**, upload the [SEC snapshot](../artifacts/runs/20261020T103950535182Z/financial_response_001.txt) as `nvidia_sec_assets.txt`, and enter the task and settings from the [saved request](generation-example/request.json). Select **Generate report**. This run used Qwen3.8-27B and produced a 351-word briefing with one cited source. Compare the [new report](generation-example/report.md), [automatic checks](generation-example/audit.json) and [run record](generation-example/run-record.json). The recorded example is a new demonstration, outside the thesis results tables.

## Run the demo locally

Configure the runtime, model and embedding service as described in the [project README](../README.md#run-with-an-authorised-runtime). Start Report Studio from the repository root.

```sh
python3.12 src/report_server.py --port 8767
```

Open http://127.0.0.1:8767 and submit the request above. To record a fresh submission, start the server in a workspace with no previous jobs. Put FFmpeg with libx264 on your PATH, then run these commands in a second terminal with a new output directory.

```sh
python3.12 -m venv .venv-record
. .venv-record/bin/activate
python -m pip install playwright==1.63.0
python -m playwright install chromium
python walkthroughs/record_generation.py --port 8767 --output ../new-live-recording
```

For the commands that verify the thesis results, see the [reproduction guide](../REPRODUCE.md).
