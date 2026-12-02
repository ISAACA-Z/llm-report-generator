#!/usr/bin/env python3
"""Verify the recorded main comparison and supplementary Codex reference runs offline."""
import argparse
from copy import deepcopy
import csv
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
MAIN = 'heldout_comparison_14'
REFERENCE = 'codex_sol56_01'
ARMS = ('report_system', 'hermes_agent', 'codex_sol56')


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compact(row):
    lengths = [item['passed'] for item in row['customization']['items'] if item['id'] == 'depth_words']
    return dict(run_id=row['run_id'], arm=row['arm'], task_id=row['task_id'], repetition=row['repetition'],
                delivered=row['delivered'], recorded_core=row['combined_completion'],
                totals=[x['supported_calculation'] for x in row['derived']],
                growth=[x['passed'] for x in row['growth']],
                facts=[x['source_supported'] for x in row['facts'] if x['value'] is not None],
                missing=[x['source_supported'] for x in row['facts'] if x['value'] is None],
                length=lengths, report_sha256=row['report_sha256'])


def passed(row):
    return row['recorded_core'] and all(row['totals']) and all(row['growth'])


def fraction(values):
    return f'{sum(values)}/{len(values)}'


def count(rows, first):
    metrics = {'quarterly_facts_and_sources': 'facts', 'totals_and_missing_dependencies': 'totals',
               'raw_growth_and_missing_dependencies': 'growth', 'explicit_word_limit': 'length'}
    records = []
    for arm in ARMS:
        group = [r for r in rows if r['arm'] == arm and (not first or r['repetition'] == 1)]
        record = dict(scope='first_runs' if first else 'all_prespecified_runs', arm=arm,
                      required_content_and_constraints=fraction([passed(r) for r in group]))
        for metric, key in metrics.items():
            record[metric] = fraction([item for r in group for item in r[key]])
        records.append(record)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference-root', type=Path, help='Verify against the original research workspace')
    parser.add_argument('--check-manifest', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.check_manifest:
        manifest = read(BASE/'MANIFEST.sha256.json')
        for name, expected in manifest.items():
            assert digest(BASE/name) == expected, name
        print(f'OK: {len(manifest)} packaged files match their manifest')

    public = BASE/'replication'
    studies = args.reference_root/'artifacts/report_study' if args.reference_root else public
    main_rows = [compact(r) for r in read(studies/MAIN/'final_results.json')]
    cases = read(public/REFERENCE/'decisions.json')
    audited = [pair['audited'] for pair in cases]
    frozen = [pair['frozen'] for pair in cases]
    assert [r['run_id'] for r in audited] == [r['run_id'] for r in frozen]
    assert all(a['report_sha256'] == b['report_sha256'] for a, b in zip(audited, frozen))
    assert sum(passed(r) for r in frozen if r['repetition'] == 1) == 2
    assert sum(passed(r) for r in frozen) == 3
    source = public / REFERENCE
    raw = read(source / 'final_results.json')
    assert frozen == [compact(r) for r in raw]
    corrected = {r['run_id']: r for r in deepcopy(raw)}
    for change in read(source / 'format_audit.json'):
        row = corrected[change['run_id']]
        item, = [v for v in row[change['kind']] if v['label'] == change['label']]
        field = change['field']
        assert item['value'] == change['gold'] and item[field] == change['before']
        report = (source / 'runs' / row['run_id'] / 'evaluated_report.md').read_text()
        assert change['lines'] and all(line in report for line in change['lines'])
        item[field] = change['after']
    for row in corrected.values():
        row['combined_completion'] = (row['delivered'] and row['format_passed'] and row['business_complete']
            and all(f['source_supported'] and f['display_precision_passed'] for f in row['facts']))
    assert audited == [compact(r) for r in corrected.values()]
    protocol = read(source / 'protocol.json')
    assert digest(source / 'generate.py') == protocol['runner_sha256']
    assert digest(source / 'input_hashes.json') == protocol['input_manifest_sha256']
    if args.reference_root:
        assert frozen == [compact(r) for r in read(studies/REFERENCE/'final_results.json')]
        original_audit = read(studies/REFERENCE/'format_audited_results.json')
        assert audited == [compact(r) for r in original_audit if r['arm'] == ARMS[-1]]
        assert main_rows == [compact(r) for r in original_audit if r['arm'] != ARMS[-1]]

    rows = main_rows + audited
    by_id = lambda items: sorted(items, key=lambda row: row['run_id'])
    assert by_id(rows) == by_id(read(public/REFERENCE/'comparison_run_decisions.json'))
    planned = {(j['task_id'], j['repetition']) for j in read(studies/MAIN/'jobs.json')}
    assert len(rows) == len({r['run_id'] for r in rows}) == 36
    assert len(planned) == 12 and sum(i == 1 for _, i in planned) == 8
    for arm in ARMS:
        assert {(r['task_id'], r['repetition']) for r in rows if r['arm'] == arm} == planned
    for row in rows:
        study = REFERENCE if row['arm'] == ARMS[-1] else MAIN
        path = studies/study/'runs'/row['run_id']/'evaluated_report.md'
        assert digest(path) == row['report_sha256'], path
    print('OK: all 24 main reports and 12 reference reports match recorded hashes')

    records = count(rows, True) + count(rows, False)
    assert records == read(public/REFERENCE/'comparison_expected_counts.json')
    with (public/REFERENCE/'comparison_results.csv').open(newline='') as source:
        assert records == list(csv.DictReader(source))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('w', newline='') as target:
            writer = csv.DictWriter(target, fieldnames=list(records[0]), lineterminator='\n')
            writer.writeheader()
            writer.writerows(records)
    for row in records:
        print(json.dumps(row))
    print('OK: all recorded counts match.')


if __name__ == '__main__':
    main()
