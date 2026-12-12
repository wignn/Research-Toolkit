#!/usr/bin/env python3
"""Pure-Python paired and independent two-group summaries with t intervals."""
import argparse
import json
import math
import statistics
import sys
from pathlib import Path

# Two-sided 95% Student-t critical values, df 1..30. Beyond this, normal limit.
T95 = [None, 12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262,
       2.228, 2.201, 2.179, 2.160, 2.145, 2.131, 2.120, 2.110, 2.101, 2.093,
       2.086, 2.080, 2.074, 2.069, 2.064, 2.060, 2.056, 2.052, 2.048, 2.045, 2.042]


def critical(df):
    return T95[df] if df < len(T95) else 1.96


def mean_ci(values):
    n = len(values)
    if n < 2:
        raise ValueError('Each group needs at least two observations')
    mean = statistics.mean(values)
    se = statistics.stdev(values) / math.sqrt(n)
    margin = critical(n - 1) * se
    return mean, [mean - margin, mean + margin]


def analyze(first, second, paired=False):
    if paired and len(first) != len(second):
        raise ValueError('Paired samples must have equal lengths')
    if len(first) < 2 or len(second) < 2:
        raise ValueError('Each group needs at least two observations')
    if paired:
        differences = [b - a for a, b in zip(first, second)]
        estimate, ci = mean_ci(differences)
        sd = statistics.stdev(differences)
        return {'design': 'paired', 'n_pairs': len(differences), 'mean_difference_second_minus_first': estimate,
                'ci95': ci, 'cohens_dz': estimate / sd if sd else None,
                'note': 'Descriptive estimate and t interval only; assumptions and p-value are not evaluated.'}
    m1, ci1 = mean_ci(first); m2, ci2 = mean_ci(second)
    n1, n2 = len(first), len(second)
    v1, v2 = statistics.variance(first), statistics.variance(second)
    estimate = m2 - m1
    se = math.sqrt(v1 / n1 + v2 / n2)
    df = (v1 / n1 + v2 / n2) ** 2 / ((v1 / n1) ** 2 / (n1 - 1) + (v2 / n2) ** 2 / (n2 - 1)) if se else n1+n2-2
    pooled_sd = math.sqrt(((n1-1)*v1+(n2-1)*v2)/(n1+n2-2))
    margin = critical(max(1, int(df))) * se
    return {'design': 'independent', 'n_first': n1, 'n_second': n2, 'mean_first': m1, 'mean_second': m2,
            'difference_second_minus_first': estimate, 'ci95': [estimate-margin, estimate+margin],
            'cohens_d': estimate/pooled_sd if pooled_sd else None, 'welch_df_approx': df,
            'note': 'Welch-style t interval; assumptions and p-value are not evaluated.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('first', help='JSON file containing numeric array for first group')
    p.add_argument('second', help='JSON file containing numeric array for second group')
    p.add_argument('--paired', action='store_true')
    a = p.parse_args()
    try:
        first = json.loads(Path(a.first).read_text(encoding='utf-8'))
        second = json.loads(Path(a.second).read_text(encoding='utf-8'))
        result = analyze([float(x) for x in first], [float(x) for x in second], a.paired)
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        print(f'Error: {exc}', file=sys.stderr); return 2

if __name__ == '__main__':
    raise SystemExit(main())
