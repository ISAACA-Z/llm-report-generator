"""Record Report Studio or a read-only terminal running the public study scripts."""
import argparse
from contextlib import ExitStack
import os
from pathlib import Path
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from urllib.request import urlopen

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = "20261020T103950535182Z"
MAIN = "replication/heldout_comparison_14"
CODEX = "replication/codex_sol56_01"
RUN = "servicenow_intuit_standard_report_system_1"
CLIPS = ("00-report-studio", "01-main", "02-codex", "03-sources", "04-checks")


def study_commands(clip, originals):
    if clip == "01-main":
        restore = 'python3 scripts/restore_study_inputs.py "$OUTPUT"'
        if originals:
            restore += ' --from-dir "$ORIGINALS"'
        return [
            restore + """ | sed -E 's| in /.*$| in restored-inputs|'""",
            "python3 scripts/verify_results.py --check-manifest | sed -n '1,2p;$p'",
            "cut -d, -f1-3 results/main_results.csv | column -s, -t",
            "cut -d, -f1,2,8 results/main_results.csv | column -s, -t",
            f"grep -n -m 1 'ServiceNow H2 revenue' {MAIN}/runs/{RUN}/evaluated_report.md",
        ]
    if clip == "02-codex":
        return [
            "python3 scripts/verify_codex_reference.py | sed -n '1p;$p'",
            f"cut -d, -f1-3 {CODEX}/comparison_results.csv | column -s, -t",
            f"jq '.[0] | {{label, before, after, gold, lines}}' {CODEX}/format_audit.json",
            f"""jq '[.[].frozen | select(.recorded_core and (.totals | all) and (.growth | all))] | {{first_passes: map(select(.repetition == 1)) | length, all_passes: length}}' {CODEX}/decisions.json""",
            f"grep -F '| ServiceNow H2 revenue |' {CODEX}/runs/servicenow_intuit_standard_codex_sol56_1/evaluated_report.md",
        ]
    studies = {
        "03-sources": [
            ("hybrid_02", "complete_reports"), ("web_period_01", "wrong_year_admitted"),
            ("financial_period_01", "completed_items"), ("full_original_02", "strict_correct"),
        ],
        "04-checks": [
            ("customization_01", "mean_body_words"), ("main_comparison_01", "task_complete"),
            ("calculation_01", "available_derived_completed"),
        ],
    }
    commands = ['python3 scripts/verify_studies.py > "$OUTPUT" && tail -1 "$OUTPUT"']
    for name, metric in studies[clip]:
        query = f'(.groups // .aggregate) | with_entries(.value |= {{reports, {metric}}})'
        commands.append(f"jq '{query}' replication/{name}/summary.json")
    if clip == "04-checks":
        commands += [
            f"""jq -r '.[] | [.candidate, .passed, ([.issues[].code] | unique | join(","))] | @tsv' {MAIN}/runs/{RUN}/validation_checks.json | column -t""",
            """jq -r '.cases[] | [.id, .expected, .observed] | @tsv' replication/terminal_reliability_02/results.json | column -t""",
        ]
    return commands


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def stop(proc):
    if proc.poll() is None:
        proc.terminate()
        proc.wait(timeout=10)


def wait_server(proc, url):
    for _ in range(100):
        if proc.poll() is not None:
            raise RuntimeError("The local recording server exited before startup.")
        try:
            with urlopen(url, timeout=1):
                return
        except OSError:
            time.sleep(0.1)
    raise TimeoutError(url)


def studio(page):
    page.wait_for_selector("#report-content h1")
    assert page.locator("html").get_attribute("lang") == "en"
    assert "NVIDIA Balance-Sheet Briefing" in page.locator("#report-content").inner_text()
    # Only the pointer overlay is added by the recorder. The application serves every control.
    page.evaluate("""() => {
        let p=document.createElement('div'); document.body.append(p);
        p.style.cssText='position:fixed;pointer-events:none;z-index:99999;width:32px;height:32px;border:2px solid #b27520;border-radius:50%;background:#ffd66844;left:-50px;top:-50px';
        addEventListener('mousemove',e=>{p.style.left=(e.clientX-16)+'px';p.style.top=(e.clientY-16)+'px'});
    }""")
    def click(selector):
        target = page.locator(selector).first
        target.scroll_into_view_if_needed()
        box = target.bounding_box()
        page.mouse.move(box["x"]+box["width"]/2,box["y"]+box["height"]/2,steps=18)
        page.wait_for_timeout(400)
        target.click()
        page.wait_for_timeout(1800)
    page.wait_for_timeout(2000)
    click("#fill-example")
    click('label.mode-card:has(input[value="hybrid"])')
    click("#open-example")
    click('[data-tab="sources"]')
    click("#source-list .source-card")
    page.wait_for_selector("#source-dialog[open]")
    page.wait_for_timeout(2000)
    click("#close-source")
    click('[data-tab="checks"]')
    click('[data-tab="activity"]')
    click('[data-tab="report"]')


def terminal_script(commands, script):
    lines = ["set -eu -o pipefail", """trap 'echo "$?" > "$DONE"' EXIT""", "sleep 1"]
    for cmd in commands:
        lines += ["clear", "printf '$ %s\\n\\n' " + shlex.quote(cmd), "sleep 0.8", cmd, "sleep 4"]
    lines += ['echo 0 > "$DONE"', "sleep 5"]
    script.write_text("\n".join(lines)+"\n")


def record(args):
    root = args.root.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, ExitStack() as stack:
        work = Path(tmp)
        port = free_port()
        url = f"http://127.0.0.1:{port}"
        env = dict(PATH=str(Path(sys.executable).parent)+os.pathsep+os.environ["PATH"],
                   HOME=str(work), LANG="en_US.UTF-8", PYTHONDONTWRITEBYTECODE="1")
        if args.clip == "00-report-studio":
            # Launch an isolated copy so opening the server never touches an existing job.
            app = work/"project"
            shutil.copytree(root/"src", app/"src")
            saved = Path("artifacts/runs")/EXAMPLE
            shutil.copytree(ROOT/saved, app/saved)
            cmd = [sys.executable, "src/report_server.py", "--port", str(port)]
            cwd = app
        else:
            term = work/"commands.sh"
            terminal_script(study_commands(args.clip, args.originals), term)
            env.update(OUTPUT=str(work/"result"), DONE=str(work/"done"), TERM="xterm-256color")
            if args.originals:
                env["ORIGINALS"] = str(args.originals.resolve())
            cmd = ["ttyd", "-i","127.0.0.1","-p",str(port),"-O","-t","fontSize=21",
                   "-t","disableLeaveAlert=true","/bin/bash",str(term)]
            cwd = root
        server = subprocess.Popen(cmd,cwd=cwd,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        stack.callback(stop,server)
        wait_server(server,url)
        pw = stack.enter_context(sync_playwright())
        browser = pw.chromium.launch()
        stack.callback(browser.close)
        size = {"width":1600,"height":960}
        ctx = browser.new_context(viewport=size, record_video_dir=work, record_video_size=size,locale="en-US")
        page = ctx.new_page()
        page.goto(url)
        if args.clip == "00-report-studio":
            studio(page)
        else:
            deadline = time.monotonic()+240
            while not (work/"done").exists():
                if time.monotonic()>deadline:
                    raise TimeoutError("The terminal commands did not complete")
                page.wait_for_timeout(250)
            if (work/"done").read_text().strip() != "0":
                raise RuntimeError("A recorded terminal command failed.")
        video = page.video
        ctx.close()
        subprocess.run(["ffmpeg","-v","error","-y","-i",str(video.path()),"-map","0:v:0",
                        "-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",
                        str(args.output/(args.clip+".mp4"))],check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip",choices=CLIPS)
    parser.add_argument("--root",type=Path,default=ROOT)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--originals",type=Path)
    record(parser.parse_args())
