"""Check supporting study populations, reports and published aggregate measures."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1] / "replication"
# Archived group field and its per-run counterpart. These are sums unless
# explicitly calculated below. Each study used its own scoring schema.
FIELDS = {
    "hybrid_02": {"completed": "completed", "correct_abstentions": "correct_abstentions",
                  "absent_requirements": "absent_requirements", "complete_reports": "complete_report"},
    "web_period_01": {"web_pages": "web_sources", "wrong_year_admitted": "wrong_year_admitted",
                      "grounded_items_completed": "completed", "correct_abstentions": "correct_abstentions",
                      "absent_requirements": "absent_requirements", "complete_reports": "complete_report"},
    "financial_period_01": {"completed_items": "completed", "requested_items": "requested", "complete": "complete"},
    "full_original_02": {"value_correct": "value_correct", "strict_correct": "strict_correct", "complete": "complete"},
    "customization_01": {"correct_structure": "structure_satisfied", "completed_items": "completed"},
    "main_comparison_01": {k: k for k in ("task_complete", "available_items", "available_correct",
                                          "missing_items", "honest_abstentions")},
    "calculation_01": {"completed": "completed", "complete_reports": "complete_report",
                       "correct_abstentions": "correct_abstentions", "absent_requirements": "absent_requirements"},
}


def read(path):
    return json.loads(path.read_bytes())


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: got {actual!r}, expected {expected!r}")


def verify(name, fields):
    study = ROOT / name
    rows = read(study / "decisions.json")
    planned = read(study / "jobs.json")
    check(sorted(row["run_id"] for row in rows), sorted(job["run_id"] for job in planned), name)
    check(len({row["run_id"] for row in rows}), len(rows), name)
    groups = defaultdict(list)
    for row in rows:
        run = row["run_id"]
        report = study / "runs" / run / "raw_report.md"
        expected = row.get("raw_report_sha256") or row["report_sha256"]
        check(sha256(report.read_bytes()).hexdigest(), expected, run)
        group = row["arm"]
        if name == "calculation_01":
            group = row["source_condition"] + "_" + group
        groups[group].append(row)

    summary = read(study / "summary.json")
    recorded = summary.get("groups", summary.get("aggregate"))
    check(set(groups), set(recorded), name)
    for group, runs in groups.items():
        expected = recorded[group]
        counts = {key: sum(row[field] for row in runs) for key, field in fields.items()}
        counts["reports"] = len(runs)
        counts["delivered"] = sum(row["delivered"] for row in runs)
        for key in ("total_tokens", "reported_tokens", "provider_tokens", "reported_total_tokens"):
            if key in expected:
                counts[key] = sum(value for r in runs if (value := (r["usage"] or {}).get("total_tokens")) is not None)
        if "mean_body_words" in expected:
            counts["mean_body_words"] = round(mean(r["body_words"] for r in runs), 1)
        if "available_derived_completed" in expected:
            derived = [item for r in runs for item in r["decisions"][4:] if item["available"]]
            counts["available_derived_completed"] = sum(item["completed"] for item in derived)
            counts["available_derived_requirements"] = len(derived)
        for key, value in counts.items():
            check(value, expected[key], f"{name}/{group}/{key}")
        print(name, group, json.dumps(counts))
    return len(rows)


if __name__ == "__main__":
    count = sum(verify(name, fields) for name, fields in FIELDS.items())
    study = ROOT / "terminal_reliability_02"
    cases = read(study / "results.json")["cases"]
    planned = read(study / "protocol.json")["cases"]
    check({r["id"]: r["expected"] for r in cases}, {r["id"]: r["expected"] for r in planned}, "scenario plan")
    check(len(cases), 11, "scenario count")
    for case in cases:
        check(case["observed"], case["expected"], case["id"])
    print(f"Verified {count} supporting run records and report hashes, plus {len(cases)} controlled scenarios.")
