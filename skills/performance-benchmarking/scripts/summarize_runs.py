#!/usr/bin/env python3
"""Summarize independent run-level metrics; no event pooling or inference."""
import argparse
import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path


def quantile(sorted_values, q):
    if not sorted_values:
        return None
    x = (len(sorted_values) - 1) * q
    lo, hi = math.floor(x), math.ceil(x)
    if lo == hi:
        return sorted_values[lo]
    return sorted_values[lo] * (1 - (x - lo)) + sorted_values[hi] * (x - lo)


def summarize(values, total):
    ordered = sorted(values)
    if not ordered:
        return dict(n=0, missing=total, min=None, max=None, mean=None,
                    median=None, q1=None, q3=None, iqr=None)
    q1, q3 = quantile(ordered, 0.25), quantile(ordered, 0.75)
    return dict(n=len(ordered), missing=total-len(ordered), min=ordered[0],
                max=ordered[-1], mean=statistics.mean(ordered),
                median=quantile(ordered, 0.5), q1=q1, q3=q3, iqr=q3-q1)


def analyze(path, groups, metrics, run_id):
    requested = [*groups, *metrics, run_id]
    if len(set(requested)) != len(requested):
        raise ValueError('Grouping, metric, and run ID column names must be distinct.')
    buckets = defaultdict(list)
    seen = set()
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError('CSV header missing.')
        if len(set(reader.fieldnames)) != len(reader.fieldnames) or '' in reader.fieldnames:
            raise ValueError('CSV contains duplicate or empty header names.')
        missing_columns = set(requested) - set(reader.fieldnames)
        if missing_columns:
            raise ValueError('Missing columns: ' + ', '.join(sorted(missing_columns)))
        for row in reader:
            line = reader.line_num
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f'Line {line}: inconsistent number of CSV fields.')
            key = tuple(row[g].strip() for g in groups)
            rid = row[run_id].strip()
            if not rid or any(not x for x in key):
                raise ValueError(f'Line {line}: blank group or run ID.')
            identity = (key, rid)
            if identity in seen:
                raise ValueError(f'Line {line}: duplicate run ID {rid!r} in group {key!r}.')
            seen.add(identity)
            record = {}
            for metric in metrics:
                raw = row[metric].strip()
                if not raw:
                    record[metric] = None
                    continue
                try:
                    value = float(raw)
                except ValueError as exc:
                    raise ValueError(f'Line {line}: invalid number in {metric!r}.') from exc
                if not math.isfinite(value):
                    raise ValueError(f'Line {line}: nonfinite number in {metric!r}.')
                record[metric] = value
            buckets[key].append(record)
    if not seen:
        raise ValueError('CSV contains no runs.')
    results = []
    for key, records in sorted(buckets.items()):
        results.append(dict(group=dict(zip(groups, key)), runs=len(records), metrics={
            metric: summarize([r[metric] for r in records if r[metric] is not None], len(records))
            for metric in metrics}))
    return dict(schema_version=1, input=str(path), unit='run', run_id=run_id,
                grouping=groups, metrics=metrics, runs=len(seen),
                quantile_method='linear interpolation, index=(n-1)*q (type 7)',
                missing_policy='empty cells excluded per metric; counts retained',
                limitations='Descriptive run summaries only; no pooled event percentiles, pairing, confidence intervals, tests, or capacity estimates.',
                groups=results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', type=Path)
    parser.add_argument('--group', nargs='+', required=True)
    parser.add_argument('--metrics', nargs='+', required=True)
    parser.add_argument('--run-id', default='run_id')
    parser.add_argument('--output', type=Path, help='Create new JSON file; refuses overwrite. Default: stdout.')
    args = parser.parse_args()
    try:
        result = analyze(args.csv_file, args.group, args.metrics, args.run_id)
        payload = json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False) + '\n'
        if args.output:
            with args.output.open('x', encoding='utf-8') as out:
                out.write(payload)
        else:
            sys.stdout.write(payload)
    except (OSError, ValueError, OverflowError, csv.Error) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
