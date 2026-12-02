"""Record a guided browser session over a checkout of the public study data."""
import argparse
import csv
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
STUDIES = {
    "hybrid_02": ("上传与网页来源", "表 6.3", "complete_reports", "完整报告", "两种来源互补时，16 次运行中有 14 份报告满足全部要求。"),
    "web_period_01": ("网页期间筛选", "表 6.4", "wrong_year_admitted", "误收年份的网页", "启用期间筛选后，误收的网页从 21 个降到 0 个。"),
    "financial_period_01": ("SEC 候选范围", "表 6.5", "completed_items", "完成项目", "将候选上限由 12 提到 100 后，完成项目从 18 个增至 24 个。"),
    "full_original_02": ("财报原文访问", "表 6.6", "strict_correct", "严格判对的项目", "沿着 prefix 组的一次弃答，检查当时可读取的材料是否包含目标数值。"),
    "customization_01": ("写作设置", "表 6.7", "mean_body_words", "平均正文词数", "在相同结构下比较 brief 和 detailed 两种设置的实际篇幅。"),
    "main_comparison_01": ("计算与校验", "表 6.8", "task_complete", "完整完成的任务", "两组各有 16 份报告。启用工具校验后，全部满足任务要求。"),
    "calculation_01": ("独立计算器", "第 6.4 节", "available_derived_completed", "已完成的可算项目", "在 hybrid 条件下，对照可算项目的完成数，57/64 与 64/64。"),
}
MAIN = "heldout_comparison_14"
CODEX = "codex_sol56_01"
RUN = "servicenow_intuit_standard_report_system_1"
PACKS = {
    "01-main": ("复现论文主对照", ["restore", "main", "report"]),
    "02-codex": ("检查 Codex 补充实验", ["codex", "audit", "rounding"]),
    "03-sources": ("来源如何影响报告", list(STUDIES)[:4]),
    "04-checks": ("写作、计算与交付", [*list(STUDIES)[4:], "revision", "faults"]),
}


def read(path):
    return json.loads(path.read_bytes())


def screen(title, source, columns, rows, caption, focus=0):
    return dict(title=title, source=source, columns=columns, rows=rows, caption=caption, focus=focus)


def command(root, *args):
    # Run the public verifier with this interpreter and return its actual stdout.
    return subprocess.run([sys.executable, *map(str, args)], cwd=root,
                          capture_output=True, text=True, check=True).stdout.splitlines()


def scenes(key, root, scratch, originals):
    base = root / "replication"
    if key in STUDIES:
        title, ref, metric, label, caption = STUDIES[key]
        prefix = f"replication/{key}"
        def totals():
            cmd = "scripts/verify_studies.py"
            rows = []
            for line in command(root, cmd):
                if line.startswith(key + " "):
                    _, arm, raw = line.split(" ", 2)
                    result = json.loads(raw)
                    rows.append([arm, result["reports"], result[metric]])
            assert rows
            focus_arm = {"hybrid_02": "hybrid", "full_original_02": "prefix"}.get(key, rows[-1][0])
            focus = next(i for i, row in enumerate(rows) if row[0] == focus_arm)
            return screen(title, f"$ python3 {cmd}   ·   {key}", ["实验组", "报告数", label], rows, caption, focus)
        def decision():
            row = read(base/key/"decisions.json")[0]
            report = base/key/"runs"/row["run_id"]/"raw_report.md"
            text = report.read_text()
            rows = []
            for item in row["decisions"][:3]:
                lines = [v["text"] for v in item.get("rows", [])]
                if lines:
                    assert all(line in text for line in lines)
                rows.append([item["label"], str(item.get("observed")), item["status"]])
            return screen("追踪一次运行", f'{prefix}/decisions.json   ·   {row["run_id"]}',
                          ["评分项目", "报告中的值", "保存的判定"], rows,
                          "用运行编号打开 runs/ 下的 raw_report.md，可逐项核对报告正文和评分。")
        return ref, title, [("运行复算", totals), ("查看逐项判定", decision)]
    if key == "restore":
        def restore():
            tool = "scripts/restore_study_inputs.py"
            out = scratch / "restored-inputs"
            args = [tool, out]
            if originals:
                args += ["--from-dir", originals]
            lines = command(root, *args)
            assert lines[-1].startswith("Verified 8 source texts, 4 evidence packets and 24 judge requests")
            label = "$ python3 " + tool + " restored-inputs"
            if originals:
                label += " --from-dir originals"
            return screen("从发行方原件恢复实验输入", label, ["输出目录", "核验结果"], [
                ["sources", "8 份财报提取文本"], ["evidence", "4 份带指纹的材料包"],
                ["judge", "24 份匿名评审请求"]], "恢复脚本逐项核对哈希。演示使用本地发行方原件；省略 --from-dir 可从发行方获取。" if originals else "恢复脚本从发行方获取原件，逐项核对提取文本、材料包和评审请求的哈希。", 1)
        return "实验输入", "恢复原始输入", [("运行恢复脚本", restore)]
    if key in ("main", "codex"):
        ref = key == "codex"
        def aggregate():
            tool = "scripts/verify_codex_reference.py" if ref else "scripts/verify_results.py"
            args = [tool] if ref else [tool, "--check-manifest"]
            records = [json.loads(l) for l in command(root, *args) if l.startswith("{")]
            scopes = [{r["arm"]:r["required_content_and_constraints"] for r in records if r["scope"] == scope}
                      for scope in ("first_runs", "all_prespecified_runs")]
            return screen("全部内容及约束通过的报告", "$ python3 " + " ".join(args),
                          ["系统", "首次 · 8 个任务", "含重复 · 12 次运行"],
                          [[k, v, scopes[1][k]] for k, v in scopes[0].items()],
                          "Codex 使用 GPT-5.6 Sol 和原生调用预算。两组历史系统使用 Qwen3.8-27B。" if ref else
                          "两组使用相同的材料和模型。重复运行单列，正文是否存在重大矛盾另行计分。", len(scopes[0])-1)
        if ref:
            return "补充对照", "离线复算", [("运行核验脚本", aggregate)]
        def narrative():
            path = "results/main_results.csv"
            with (root/path).open(newline="") as source:
                records = list(csv.DictReader(source))
            return screen("单独核对叙述一致性", path, ["范围", "实验组", "无重大叙述矛盾"],
                          [[r["scope"], r["arm"], r["no_major_narrative_contradictions"]] for r in records],
                          "首轮报告中，两组分别有 3/8 和 1/8 未出现重大叙述矛盾。这里读的是单独评分的指标。", 1)
        def settings():
            rows = read(base/MAIN/"final_results.json")
            groups = {}
            for row in rows:
                group = groups.setdefault(row["profile"], {})
                scores = group.setdefault(row["arm"], [])
                scores.append(row["combined_completion"] and all(x["supported_calculation"] for x in row["derived"])
                              and all(x["passed"] for x in row["growth"]))
            table = [[profile, *[f"{sum(g[arm])}/{len(g[arm])}" for arm in ("report_system","hermes_agent")]]
                     for profile,g in groups.items()]
            return screen("按任务设置复算综合通过数", "replication/heldout_comparison_14/final_results.json",
                          ["写作或材料条件", "报告系统", "Hermes"], table,
                          "按任务设置分组，保留预先指定的重复运行。可用 task_id 和 repetition 找回每份报告。")
        return "表 6.1 / 6.2 / E.1", "离线复算", [("运行核验脚本", aggregate), ("叙述一致性", narrative), ("按设置分组", settings)]
    if key in ("report","rounding"):
        codex = key == "rounding"
        rid = "servicenow_intuit_standard_codex_sol56_1" if codex else RUN
        path = Path("replication", CODEX if codex else MAIN,"runs",rid,"evaluated_report.md")
        def excerpt():
            lines = (root/path).read_text().splitlines()
            needle = "| ServiceNow H2 revenue |" if codex else "- ServiceNow H2 revenue"
            i = next(i for i,l in enumerate(lines) if l.startswith(needle))
            return screen("定位 ServiceNow 半年收入", str(path), ["行号", "报告原文"], [[i+1, lines[i]]],
                          "标准任务要求将展示值 2.80 与 2.96 相加。此报告先加原始金额，最终写成了 5.75。" if codex else
                          "任务要求按展示值相加。打开报告对应行，可以看到系统给出的 5.76 十亿美元。")
        return "原始报告", "核对一行报告", [("打开报告原文", excerpt)]
    if key == "audit":
        def audit():
            path = Path("replication", CODEX, "format_audit.json")
            edits = read(root/path)
            return screen("检查格式复核怎样改变评分", str(path), ["报告原文", "原判", "复核"], [
                [c["lines"][0], str(c["before"]), str(c["after"])] for c in edits[:2]],
                "两行均含 USD 前缀。对 36 份报告统一复核格式后，Codex 从 2/8、3/12 变为 7/8、9/12。")
        return "逐项改判", "数值格式复核", [("打开复核证据", audit)]
    if key == "revision":
        def checks():
            path = Path("replication", MAIN, "runs", RUN, "validation_checks.json")
            rows = [[c["candidate"].split("/")[-1], str(c["passed"]), ", ".join(dict.fromkeys(i["code"] for i in c["issues"])) or "—"] for c in read(root/path)]
            return screen("同一次运行的四次稿件校验", str(path), ["候选稿", "通过", "检查发现"], rows,
                          "沿着同一个运行编号，查看前三稿的期间或日期问题，以及通过校验的第四稿。", 3)
        return "表 6.9", "反馈修订", [("打开候选稿检查", checks)]
    path = Path("replication/terminal_reliability_02/results.json")
    def faults():
        lines = command(root,"scripts/verify_studies.py")
        cases = read(root/path)["cases"]
        assert len(cases)==11 and "11 controlled scenarios" in lines[-1]
        return screen("核对预期和实际交付状态", "$ python3 scripts/verify_studies.py   ·   terminal_reliability_02",
                      ["场景（节选）", "预期", "实际"], [[c["id"],c["expected"],c["observed"]] for c in cases if c["id"] in
                      ("healthy","provider_timeout","repair_once","repeated_invalid_draft")],
                      "脚本校验了全部 11 个场景。超时、成功修订和反复提交无效稿件有不同的预期结果。", 3)
    return "表 6.10", "交付可靠性", [("核验 11 个场景", faults)]


def record(args):
    root = args.root.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    title, keys = PACKS[args.clip]
    with tempfile.TemporaryDirectory() as temp, sync_playwright() as pw:
        scratch = Path(temp)
        chapters = [scenes(k, root, scratch, args.originals.resolve() if args.originals else None) for k in keys]
        browser = pw.chromium.launch()
        size = {"width":1440, "height":810}
        context = browser.new_context(viewport=size, record_video_dir=scratch, record_video_size=size)
        page = context.new_page()
        page.expose_function("loadStep", lambda i,j: chapters[i][2][j][1]())
        page.goto((HERE/"viewer.html").as_uri())
        page.evaluate("([title, items]) => setup(title,items)", [title, [
            [ref,label,[b for b,_ in actions]] for ref,label,actions in chapters]])
        pos = (700, 650)
        def aim(loc):
            nonlocal pos
            box = loc.bounding_box()
            x = box["x"] + min(box["width"]*0.56,190)
            y = box["y"] + box["height"]/2
            for i in range(1,17):
                frac = (1-math.cos(math.pi*i/16))/2
                page.mouse.move(pos[0]+(x-pos[0])*frac,pos[1]+(y-pos[1])*frac)
                page.wait_for_timeout(22)
            pos = x,y
        page.wait_for_timeout(1200)
        for i, (_, _, steps) in enumerate(chapters):
            tab = page.locator("nav button").nth(i)
            aim(tab)
            page.mouse.click(*pos)
            page.wait_for_timeout(650)
            for j, _ in enumerate(steps):
                action = page.locator("#actions button").nth(j)
                aim(action)
                page.mouse.click(*pos)
                page.wait_for_selector(f'[data-loaded="{i}-{j}"]', timeout=180000)
                aim(page.locator("tbody tr.focus td").last)
                page.wait_for_timeout(4800)
        video = page.video
        context.close()
        source = video.path()
        browser.close()
        target = args.output/(args.clip+".mp4")
        subprocess.run(["ffmpeg","-v","error","-y","-i",str(source),"-c:v","libx264","-crf","18",
                        "-pix_fmt","yuv420p","-movflags","+faststart","-an",str(target)],check=True)
        print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", choices=PACKS)
    parser.add_argument("--root", type=Path, default=HERE.parent)
    parser.add_argument("--originals", type=Path, help="Directory containing the eight original issuer files")
    parser.add_argument("--output", type=Path, required=True)
    record(parser.parse_args())
