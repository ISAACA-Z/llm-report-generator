"""Run a frozen input in a fresh Codex CLI session and retain its output and trace."""
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time

OUT = Path(__file__).resolve().parent
OLD = OUT.parent / "heldout_comparison_14"
MODEL = "gpt-5.6-sol"
ARM = "codex_sol56"
FEATURES_OFF = ["apps", "plugins", "browser_use", "computer_use", "image_generation",
                "multi_agent", "memories", "hooks", "shell_snapshot"]

def read(p):
    return json.loads(p.read_text())

def save(p, item):
    p.write_text(json.dumps(item, indent=2, ensure_ascii=False) + "\n")

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def inputs(original):
    work = original / "workspace"
    corpus = work / "corpus"
    paths = [work / "count_words.py", corpus / "manifest.json"]
    for item in read(corpus / "manifest.json"):
        paths.append(work / item["path"])
    return paths

def freeze():
    assert not (OUT / "protocol.json").exists()
    jobs, hashes = [], {}
    for job in read(OLD / "jobs.json"):
        if job["arm"] != "hermes_agent":
            continue
        orig = OLD / "runs" / job["run_id"]
        rid = job["run_id"].replace("hermes_agent", ARM)
        jobs.append(dict(job, arm=ARM, run_id=rid))
        for path in [orig / "agent_input.json", orig / "evidence_ledger.json", *inputs(orig)]:
            hashes[str(path.relative_to(OLD))] = digest(path)
    assert len(jobs) == 12
    for filename in ["tasks.json", "final_results.json", "protocol.json"]:
        hashes[filename] = digest(OLD / filename)
    hashes.update({str(p.relative_to(OLD)): digest(p) for p in (OLD / "analysis_code").glob("*.py")})
    save(OUT / "input_hashes.json", hashes)
    shutil.copy2(OLD / "tasks.json", OUT / "tasks.json")
    save(OUT / "jobs.json", jobs)
    save(OUT / "protocol.json", dict(model=MODEL, reasoning_effort="high", cli="0.172.0",
        timeout_seconds=900, budget="Native Codex CLI wall-clock ceiling. Per-response output and native iteration caps are not matched. Retain all attempts.",
        web_search="disabled", comparison="Eight frozen tasks and four prespecified repeats. Reuse historical arms. Same user JSON, source files and helper. No previous outputs or reference data placed in workspaces.",
        evaluator="Original frozen deterministic evaluation, extraction audit, blinded DeepSeek rubric and evidence audit. No regeneration for quality.",
        input_manifest_sha256=digest(OUT / "input_hashes.json"), runner_sha256=digest(Path(__file__))))

def invoke(wd, profile, prompt, run):
    # Isolate user/project instructions and memory; the CLI uses its existing login.
    (profile / "auth.json").symlink_to(Path.home() / ".codex/auth.json")
    env = {k:v for k,v in os.environ.items() if not k.startswith("CODEX_")}
    env["CODEX_HOME"] = str(profile)
    cmd = ["codex", "exec", "--ignore-user-config", "--ignore-rules", "--skip-git-repo-check",
           "-m", MODEL, "-C", str(wd), "-s", "workspace-write", "--json",
           "-c", 'model_reasoning_effort="high"', "-c", 'web_search="disabled"',
           "-c", 'approval_policy="never"', "-c", 'project_doc_max_bytes=0',
           "-c", 'sandbox_workspace_write.network_access=false', "-o", str(run / "final_answer.md")]
    for feature in FEATURES_OFF:
        cmd.extend(["--disable", feature])
    cmd.append("-")
    start = time.monotonic()
    with (run/"events.jsonl").open("w") as trace, (run/"cli.log").open("w") as log:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=trace, stderr=log, cwd=wd,
                                env=env, start_new_session=True)
        try:
            proc.communicate(prompt.encode(), timeout=900)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()
    elapsed = round(time.monotonic()-start, 3)
    sessions = list((profile/"sessions").rglob("rollout*.jsonl"))
    if len(sessions)==1:
        with sessions[0].open() as source, (run/"telemetry.jsonl").open("w") as dest:
            for line in source:
                event = json.loads(line)
                payload = event["payload"]
                if event["type"] == "turn_context":
                    settings = {k:payload.get(k) for k in ("model","effort","sandbox_policy")}
                    dest.write(json.dumps(dict(type="settings", **settings))+"\n")
                elif event["type"]=="event_msg" and payload.get("type")=="token_count" and payload.get("info"):
                    dest.write(json.dumps(dict(type="usage", **payload["info"]))+"\n")
    return proc.returncode, elapsed

def run_one(job=None):
    with tempfile.TemporaryDirectory(prefix="report_workspace_") as work, tempfile.TemporaryDirectory(prefix="report_cli_") as state:
        wd, profile = Path(work).resolve(), Path(state).resolve()
        if job is None:
            run = OUT / "preflight"
            run.mkdir(exist_ok=True)
            code, elapsed = invoke(wd, profile, "Use the shell to write OK to ready.txt in this directory, then reply OK.", run)
            print(code, elapsed, (wd/"ready.txt").exists(), flush=True)
            return
        run = OUT / "runs" / job["run_id"]
        run.mkdir(parents=True, exist_ok=False)
        orig = OLD / "runs" / job["run_id"].replace(ARM,"hermes_agent")
        for path in inputs(orig):
            dest = wd / path.relative_to(orig/"workspace")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, dest)
        for filename in ["agent_input.json", "evidence_ledger.json"]:
            shutil.copyfile(orig/filename, run/filename)
        (wd/"work/outputs").mkdir(parents=True)
        code, elapsed = invoke(wd, profile, json.dumps(read(run/"agent_input.json"),ensure_ascii=False), run)
        report = wd/"work/outputs/final_report.md"
        answer = run/"final_answer.md"
        body = report.read_text() if report.is_file() else ""
        if not body.strip() and answer.is_file() and len(answer.read_text().split())>80:
            body = answer.read_text()
        (run/"evaluated_report.md").write_text(body)
        events = [json.loads(line) for line in (run/"events.jsonl").read_text().splitlines() if line.strip()]
        total = next((e["usage"] for e in reversed(events) if e.get("type")=="turn.completed"), {})
        calls = None
        if (run/"telemetry.jsonl").exists():
            snaps = [json.loads(line) for line in (run/"telemetry.jsonl").read_text().splitlines()]
            totals = {json.dumps(s["total_token_usage"],sort_keys=True) for s in snaps if
                      s["type"]=="usage"}
            calls = len(totals)
        save(run/"run_manifest.json", dict(**job, status="completed" if code==0 else "cli_failed",
             exit_code=code, elapsed_seconds=elapsed, model_calls=calls or 0, native_usage=total,
             usage={"total_tokens":total["input_tokens"]+total["output_tokens"]} if "input_tokens" in total else {},
             report_sha256=digest(run/"evaluated_report.md")))
        print(job["run_id"], code, len(body), elapsed, flush=True)

if __name__ == "__main__":
    if sys.argv[1]=="probe":
        run_one()
    elif sys.argv[1]=="freeze":
        freeze()
    else:
        assert all(digest(OLD / p)==h for p,h in read(OUT/"input_hashes.json").items())
        assert read(OUT/"protocol.json")["runner_sha256"] == digest(Path(__file__))
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(run_one, read(OUT/"jobs.json")))
        save(OUT/"execution_complete.json", {"attempted":12})
