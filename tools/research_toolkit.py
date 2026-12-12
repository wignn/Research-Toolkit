#!/usr/bin/env python3
"""Offline-first research utilities. Network metadata checks are opt-in."""
import argparse
import csv
import json
import re
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

DOI_RE = re.compile(r"^10\.\d{4,9}/[-._;()/:A-Z0-9]+$", re.I)


def read_csv(path):
    with Path(path).open(newline='', encoding='utf-8-sig') as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            raise ValueError('CSV must include a header row')
        return list(reader), reader.fieldnames


def parse_bibtex(text):
    """Parse common BibTeX fields without pretending to support every macro."""
    entries = []
    for match in re.finditer(r'@([\w-]+)\s*\{\s*([^,]+)\s*,(.*?)(?=\n\s*@|\Z|\}\s*$)', text, re.S):
        kind, key, body = match.groups()
        fields = {}
        chunks, start, depth, quoted, escaped = [], 0, 0, False, False
        for index, char in enumerate(body):
            if escaped:
                escaped = False
            elif char == '\\' and quoted:
                escaped = True
            elif char == '"':
                quoted = not quoted
            elif not quoted and char == '{':
                depth += 1
            elif not quoted and char == '}':
                depth = max(0, depth - 1)
            elif not quoted and depth == 0 and char == ',':
                chunks.append(body[start:index]); start = index + 1
        chunks.append(body[start:])
        for chunk in chunks:
            field = re.match(r'\s*([\w-]+)\s*=\s*(.*?)\s*$', chunk, re.S)
            if not field:
                continue
            value = field.group(2).strip().rstrip(',').strip().strip('{}"').replace('\\&', '&')
            fields[field.group(1).lower()] = value
        entries.append({'type': kind.lower(), 'key': key.strip(), **fields})
    return entries


def dataset_audit(args):
    rows, columns = read_csv(args.csv)
    missing = {c: sum(1 for row in rows if row.get(c) is None or not row[c].strip()) for c in columns}
    duplicate_ids = {'column': args.id, 'count': 0, 'values': []}
    if args.id:
        if args.id not in columns:
            raise ValueError(f'ID column not found: {args.id}')
        values = [row[args.id].strip() for row in rows if row.get(args.id, '').strip()]
        duplicates = sorted(value for value, count in Counter(values).items() if count > 1)
        duplicate_ids.update(count=len(duplicates), values=duplicates)
    report = {'file': Path(args.csv).name, 'rows': len(rows), 'columns': columns,
              'missing_by_column': missing, 'duplicate_ids': duplicate_ids}
    print(json.dumps(report, ensure_ascii=False, indent=2))


def parse_ris(text):
    mapping = {'TY': 'type', 'TI': 'title', 'T1': 'title', 'AU': 'author', 'A1': 'author',
               'PY': 'year', 'Y1': 'year', 'JO': 'journal', 'JF': 'journal', 'T2': 'booktitle',
               'DO': 'doi', 'UR': 'url'}
    entries, current = [], {}
    for line in text.splitlines():
        match = re.match(r'^([A-Z0-9]{2})\s+-\s+(.*)$', line)
        if not match:
            continue
        tag, value = match.groups()
        if tag == 'TY' and current:
            entries.append(current); current = {}
        if tag == 'ER':
            if current: entries.append(current); current = {}
            continue
        field = mapping.get(tag)
        if field and value.strip():
            value = value.strip()
            if field == 'author' and field in current:
                current[field] += ' and ' + value
            else:
                current[field] = value
    if current:
        entries.append(current)
    for index, entry in enumerate(entries, 1):
        entry.setdefault('key', f'ris-{index}')
    return entries


def literature_matrix(args):
    text = Path(args.bib).read_text(encoding='utf-8-sig')
    entries = parse_ris(text) if Path(args.bib).suffix.lower() == '.ris' else parse_bibtex(text)
    if not entries:
        raise ValueError('No supported BibTeX or RIS entries found')
    fields = ['type', 'key', 'author', 'year', 'title', 'journal', 'booktitle', 'doi', 'url']
    writer = csv.DictWriter(sys.stdout, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    for entry in entries:
        writer.writerow({k: entry.get(k, '') for k in fields})


def verify_number(args):
    rows, columns = read_csv(args.csv)
    if args.column not in columns:
        raise ValueError(f'Column not found: {args.column}')
    observed = []
    for row in rows:
        value = (row.get(args.column) or '').strip()
        if value:
            try:
                observed.append(float(value))
            except ValueError as exc:
                raise ValueError(f'Non-numeric value in {args.column}: {value}') from exc
    expected = float(args.expected)
    if not any(abs(value - expected) <= args.tolerance for value in observed):
        print(f'mismatch: {expected:g} not found in {args.column}; observed={observed}', file=sys.stderr)
        return 1
    print(json.dumps({'status': 'match', 'expected': expected, 'column': args.column}))
    return 0


def fetch_json(url, timeout):
    request = urllib.request.Request(url, headers={'User-Agent': 'ResearchToolkit/4.0 (metadata lookup; no contact supplied)'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.load(response)


def lookup_crossref(doi, timeout=10):
    encoded = urllib.parse.quote(doi, safe='')
    body = fetch_json(f'https://api.crossref.org/works/{encoded}', timeout)
    item = body.get('message', {})
    return {'title': item.get('title'), 'doi': item.get('DOI'), 'author': item.get('author'),
            'published': item.get('published-print') or item.get('published-online'), 'container-title': item.get('container-title')}


def lookup_openalex(doi, timeout=10):
    url = 'https://api.openalex.org/works/https://doi.org/' + urllib.parse.quote(doi, safe='/')
    item = fetch_json(url, timeout)
    normalized = re.sub(r'^https?://doi\.org/', '', str(item.get('doi', '')), flags=re.I)
    return {'title': item.get('display_name'), 'doi': normalized, 'publication_year': item.get('publication_year'),
            'authorships': item.get('authorships'), 'primary_location': item.get('primary_location')}


def lookup_semantic_scholar(doi, timeout=10):
    url = 'https://api.semanticscholar.org/graph/v1/paper/DOI:' + urllib.parse.quote(doi, safe='') + '?fields=title,year,authors,externalIds'
    item = fetch_json(url, timeout)
    return {'title': item.get('title'), 'year': item.get('year'), 'authors': item.get('authors'), 'externalIds': item.get('externalIds')}


def doi_check(args):
    doi = args.doi.strip()
    doi = re.sub(r'^https?://(dx\.)?doi\.org/', '', doi, flags=re.I)
    if not DOI_RE.fullmatch(doi):
        print('Invalid DOI syntax', file=sys.stderr)
        return 1
    if args.offline:
        print(json.dumps({'doi': doi, 'syntax_valid': True, 'metadata_verified': False, 'mode': 'offline'}))
        return 0
    providers = []
    for name, lookup in [('Crossref', lookup_crossref), ('OpenAlex', lookup_openalex), ('Semantic Scholar', lookup_semantic_scholar)]:
        try:
            record = lookup(doi, args.timeout)
            providers.append({'provider': name, 'found': bool(record.get('title') or record.get('doi') or record.get('externalIds')),
                              **record})
        except urllib.error.HTTPError as exc:
            providers.append({'provider': name, 'found': False, 'http_status': exc.code})
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            providers.append({'provider': name, 'error': str(exc)})
    print(json.dumps({'doi': doi, 'syntax_valid': True, 'metadata_verified': any(p.get('found') for p in providers), 'providers': providers}, ensure_ascii=False, indent=2))
    return 0 if any(p.get('found') for p in providers) else 1


def stats(args):
    rows, columns = read_csv(args.csv)
    groups = defaultdict(list)
    seen = set()
    if args.group not in columns or args.metric not in columns:
        raise ValueError('Group and metric columns must exist')
    for row in rows:
        key = (row[args.group], row.get(args.id, '') if args.id else '')
        if args.id and key in seen:
            raise ValueError(f'Duplicate observation ID: {key[1]} in group {key[0]}')
        seen.add(key)
        raw = (row.get(args.metric) or '').strip()
        if not raw:
            continue
        try:
            groups[row[args.group]].append(float(raw))
        except ValueError as exc:
            raise ValueError(f'Non-numeric metric: {raw}') from exc
    output = []
    for group, values in sorted(groups.items()):
        mean = statistics.mean(values)
        sd = statistics.stdev(values) if len(values) > 1 else None
        output.append({'group': group, 'n': len(values), 'mean': mean, 'sd': sd, 'median': statistics.median(values)})
    print(json.dumps({'metric': args.metric, 'groups': output, 'note': 'Descriptive statistics only; inferential tests and assumptions are not evaluated.'}, indent=2))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('dataset-audit', help='Report CSV missing values and duplicate IDs')
    p.add_argument('csv'); p.add_argument('--id'); p.set_defaults(func=dataset_audit)
    p = sub.add_parser('literature-matrix', help='Export common BibTeX fields as CSV')
    p.add_argument('bib'); p.set_defaults(func=literature_matrix)
    p = sub.add_parser('verify-number', help='Check a manuscript number against CSV values')
    p.add_argument('csv'); p.add_argument('--column', required=True); p.add_argument('--expected', required=True); p.add_argument('--tolerance', type=float, default=1e-9); p.set_defaults(func=verify_number)
    p = sub.add_parser('doi-check', help='Validate DOI syntax or verify metadata online')
    p.add_argument('doi'); p.add_argument('--offline', action='store_true'); p.add_argument('--timeout', type=float, default=10); p.set_defaults(func=doi_check)
    p = sub.add_parser('summarize', help='Descriptive summaries from CSV')
    p.add_argument('csv'); p.add_argument('--group', required=True); p.add_argument('--metric', required=True); p.add_argument('--id'); p.set_defaults(func=stats)
    args = parser.parse_args(argv)
    try:
        result = args.func(args)
        return result if isinstance(result, int) else 0
    except (OSError, ValueError, csv.Error) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
