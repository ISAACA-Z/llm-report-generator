"""Submit one live Report Studio task and record its original UI."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT/"artifacts/runs/20261020T103950535182Z"
TASK = "nvidia_assets_upload"
PROMPT = ("Write a short factual NVIDIA balance-sheet briefing using the uploaded SEC company-facts "
          "snapshot. Give the latest fiscal year-end and prior fiscal year-end total assets in USD. "
          "Distinguish reporting dates from filing dates and cite the source. Do not add duplicate "
          "filings or infer causes for changes in assets.")


def record(port, output):
    body = (EXAMPLE/"financial_response_001.txt").read_bytes()
    expected = json.loads((EXAMPLE/"evidence_ledger.json").read_bytes())[0]["raw_response_sha256"]
    if hashlib.sha256(body).hexdigest() != expected:
        raise ValueError("SEC snapshot differs from the archived source")
    files = [dict(name="nvidia_sec_assets.txt",mimeType="text/plain",buffer=body)]
    output.mkdir(parents=True,exist_ok=False)
    url = f"http://127.0.0.1:{port}"
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        size = {"width":1600,"height":960}
        ctx = browser.new_context(locale="en-US",viewport=size,record_video_size=size,record_video_dir=output)
        page = ctx.new_page()
        try:
            page.goto(url)
            api = ctx.request
            jobs = api.get(url+"/api/jobs").json()
            if jobs:
                raise ValueError("Use a fresh local server workspace for this recording.")
            page.wait_for_selector("#task")
            page.evaluate("""() => {
                const p=document.createElement('div');document.body.append(p);
                p.style.cssText='position:fixed;pointer-events:none;z-index:99999;width:32px;height:32px;border:2px solid #b27520;border-radius:50%;background:#ffd66844;left:-50px;top:-50px';
                addEventListener('mousemove',e=>{p.style.left=(e.clientX-16)+'px';p.style.top=(e.clientY-16)+'px'});
            }""")
            def focus(selector):
                loc = page.locator(selector).first
                loc.scroll_into_view_if_needed()
                box = loc.bounding_box()
                page.mouse.move(box["x"]+box["width"]/2,box["y"]+box["height"]/2,steps=15)
                page.wait_for_timeout(350)
                return loc
            def click(selector):
                focus(selector).click()
                page.wait_for_timeout(1250)
            page.wait_for_timeout(1200)
            focus("#task").fill(PROMPT)
            page.locator("#task").evaluate("e=>{e.setSelectionRange(0,0);e.scrollTop=0}")
            page.wait_for_timeout(1600)
            focus("#upload-zone")
            page.locator("#file-input").set_input_files(files)
            page.wait_for_function("document.querySelector('#uploaded-files').textContent.includes('nvidia_sec_assets.txt')")
            page.wait_for_timeout(1800)
            focus("#style").select_option("concise_briefing")
            focus("#depth").select_option("brief")
            focus("#max-words").fill("450")
            page.wait_for_timeout(1300)
            with page.expect_response(lambda r: r.url==url+"/api/jobs" and r.request.method=="POST") as submitted:
                click("#generate")
            response = submitted.value
            if not response.ok:
                raise RuntimeError(f"Submission returned HTTP {response.status}")
            job_id = response.json()["id"]
            print("Submitted",job_id,flush=True)
            # Keep the genuine progress panel visible while the existing CLI runs.
            page.locator("#workspace-title").scroll_into_view_if_needed()
            deadline = time.monotonic()+600
            while time.monotonic()<deadline:
                detail = api.get(url+"/api/jobs/"+job_id).json()
                state = detail["job"]["status"]
                if state not in ("queued","running"):
                    break
                page.wait_for_timeout(1000)
            else:
                raise TimeoutError("The generation job is still running.")
            print("Generation status:",state,flush=True)
            if state != "completed" or not detail["report"].strip() or not detail["sources"]:
                raise RuntimeError(f"Job {job_id} did not deliver a sourced report ({state}).")
            page.wait_for_selector("#report-content:not([hidden])",timeout=15000)
            page.locator("#workspace-title").scroll_into_view_if_needed()
            page.wait_for_timeout(2800)
            click('[data-tab="sources"]')
            click("#source-list .source-card")
            page.wait_for_timeout(1400)
            click("#close-source")
            click('[data-tab="checks"]')
            page.wait_for_timeout(1300)
            click('[data-tab="activity"]')
            click('[data-tab="report"]')
            page.wait_for_timeout(1300)
        finally:
            video=page.video
            ctx.close()
            source=video.path()
            browser.close()
    ff=["ffmpeg","-v","error","-i",str(source),"-map","0:v:0"]
    subprocess.run(ff+["-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",
                       str(output/"live-generation.mp4")],check=True)
    receipt=dict(run_id=job_id, task_id=TASK, source_mode="uploaded_only", files=[f["name"] for f in files],
                 report_sha256=hashlib.sha256(detail["report"].encode()).hexdigest(),
                 recorded_elapsed_seconds=detail["summary"].get("elapsed_seconds"),
                 automatic_passed=detail["audit"].get("automatic_passed"),idle_seconds_removed=0)
    (output/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port",type=int,default=8767)
    parser.add_argument("--output",type=Path,required=True,help="New directory for this run")
    args=parser.parse_args()
    record(args.port,args.output)
