#!/usr/bin/env python3
"""Plot a CSV numeric column by category with optional uncertainty bars."""
import argparse
import csv
import statistics
import sys
from pathlib import Path


def load_groups(path, group_col, value_col, error_col=None):
    groups = {}
    with Path(path).open(newline='', encoding='utf-8-sig') as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or group_col not in reader.fieldnames or value_col not in reader.fieldnames:
            raise ValueError('Group and value columns must exist in CSV header')
        if error_col and error_col not in reader.fieldnames:
            raise ValueError('Error column does not exist')
        for row_num, row in enumerate(reader, 2):
            group = (row.get(group_col) or '').strip()
            if not group:
                raise ValueError(f'Missing group at row {row_num}')
            try:
                value = float(row[value_col])
                error = float(row[error_col]) if error_col and row.get(error_col, '').strip() else None
            except ValueError as exc:
                raise ValueError(f'Invalid numeric value at row {row_num}') from exc
            groups.setdefault(group, []).append((value, error))
    if not groups:
        raise ValueError('CSV contains no data rows')
    return groups


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv')
    parser.add_argument('--group', required=True)
    parser.add_argument('--value', required=True)
    parser.add_argument('--error', help='Optional precomputed uncertainty column, for example CI half-width')
    parser.add_argument('--kind', choices=('bar', 'line', 'scatter'), default='bar')
    parser.add_argument('--title', default='')
    parser.add_argument('--x-label', default='')
    parser.add_argument('--y-label', required=True)
    parser.add_argument('--output', required=True, help='SVG, PDF, or PNG path')
    parser.add_argument('--dpi', type=int, default=300, help='PNG resolution; output is rendered at this DPI')
    args = parser.parse_args(argv)
    try:
        output = Path(args.output)
        if output.suffix.lower() not in {'.svg', '.pdf', '.png'}:
            raise ValueError('Output extension must be .svg, .pdf, or .png')
        if args.dpi < 72 or args.dpi > 1200:
            raise ValueError('DPI must be between 72 and 1200')
        groups = load_groups(args.csv, args.group, args.value, args.error)
        try:
            import matplotlib
            matplotlib.use('Agg')
            import matplotlib.pyplot as plt
        except ImportError as exc:
            raise ValueError('Matplotlib is required; install it in an isolated environment (see skill documentation)') from exc
        labels = list(groups)
        values = [statistics.mean(v for v, _ in groups[k]) for k in labels]
        errors = None
        if args.error:
            error_values = []
            for key in labels:
                group_errors = [err for _, err in groups[key]]
                if any(err is None for err in group_errors):
                    raise ValueError('Every row needs an error value when --error is specified')
                error_values.append(statistics.mean(group_errors))
            errors = error_values
        positions = list(range(len(labels)))
        fig, ax = plt.subplots(figsize=(7, 4), layout='constrained')
        if args.kind == 'bar':
            ax.bar(positions, values, yerr=errors, capsize=3 if errors else 0, color='#35635a', edgecolor='#203c37')
        elif args.kind == 'line':
            ax.errorbar(positions, values, yerr=errors, marker='o', color='#35635a', capsize=3 if errors else 0)
        else:
            ax.errorbar(positions, values, yerr=errors, fmt='o', color='#35635a', capsize=3 if errors else 0)
        ax.set_xticks(positions, labels)
        ax.set_xlabel(args.x_label or args.group)
        ax.set_ylabel(args.y_label)
        if args.title:
            ax.set_title(args.title)
        ax.spines[['top', 'right']].set_visible(False)
        fig.savefig(output, dpi=args.dpi, bbox_inches='tight')
        plt.close(fig)
        print(f'Created {output} ({output.suffix[1:].upper()}; DPI={args.dpi if output.suffix.lower()==".png" else "vector"})')
        return 0
    except (OSError, ValueError, csv.Error) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
