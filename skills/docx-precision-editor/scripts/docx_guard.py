#!/usr/bin/env python3
"""Read-only DOCX inventory/diff and narrowly scoped text replacement. Requires lxml."""
import argparse
import copy
import hashlib
import json
import sys
import zipfile
from pathlib import Path

try:
    from lxml import etree as ET
except ImportError:
    sys.exit('This optional helper requires lxml in your Python environment.')

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XML_SPACE = '{http://www.w3.org/XML/1998/namespace}space'
MAIN = 'word/document.xml'
LIMIT_BYTES = 256 * 1024 * 1024
LIMIT_PARTS = 5000
MARKERS = ('fldChar', 'instrText', 'fldSimple', 'sdt', 'bookmarkStart', 'bookmarkEnd',
           'commentRangeStart', 'commentRangeEnd', 'commentReference', 'ins', 'del',
           'moveFrom', 'moveTo', 'hyperlink', 'sectPr', 'pPr', 'rPr', 'numPr', 'tblPr',
           'tblGrid', 'trPr', 'tcPr', 'drawing', 'pict', 'object', 'footnoteReference',
           'endnoteReference', 'permStart', 'permEnd')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_hash(path):
    with path.open('rb') as stream:
        h = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
        return h.hexdigest()


def parse(data):
    tree = ET.fromstring(data, parser=ET.XMLParser(resolve_entities=False, no_network=True,
                                                 load_dtd=False, huge_tree=False))
    if tree.getroottree().docinfo.doctype:
        raise ValueError('DOCTYPE not supported.')
    return tree


def canon(node):
    return ET.tostring(node, method='c14n', with_comments=True)


def check_zip(z):
    infos = z.infolist()
    names = [i.filename for i in infos]
    if len(infos) > LIMIT_PARTS or sum(i.file_size for i in infos) > LIMIT_BYTES:
        raise ValueError('Archive exceeds helper resource limits.')
    if len(set(names)) != len(names):
        raise ValueError('Duplicate ZIP entries.')
    if any(i.flag_bits & 1 for i in infos):
        raise ValueError('Encrypted ZIP entries unsupported.')
    if MAIN not in names or '[Content_Types].xml' not in names:
        raise ValueError('Not a supported Word OOXML package.')
    return infos


def structural_hash(tree):
    """Ignore w:t contents and xml:space only; everything else is retained."""
    clone = copy.deepcopy(tree)
    for node in clone.iter(W + 't'):
        node.text = None
        node.attrib.pop(XML_SPACE, None)
    return sha(canon(clone))


def field_text_hash(tree):
    """Ordered fingerprint of text/instructions and delimiters in complex fields."""
    depth = 0
    result = []
    for n in tree.iter():
        if n.tag == W+'fldChar':
            kind = n.get(W+'fldCharType')
            result.append(('marker', kind, depth))
            if kind == 'begin':
                depth += 1
            elif kind == 'end':
                depth -= 1
        elif depth > 0 and n.tag in (W+'t', W+'instrText', W+'delText'):
            result.append((n.tag, depth, n.text or ''))
    return {'hash': sha(json.dumps(result, ensure_ascii=False).encode()), 'final_depth': depth}


def inventory(z):
    parts = {}
    for i in check_zip(z):
        if i.is_dir():
            continue
        data = z.read(i)
        item = {'bytes': len(data), 'sha256': sha(data)}
        if i.filename.startswith('word/') and i.filename.endswith('.xml'):
            tree = parse(data)
            item['structure_ignoring_w_t_text'] = structural_hash(tree)
            markers = {}
            for name in MARKERS:
                nodes = list(tree.iter(W+name))
                if nodes:
                    # Hash exact canonicalized objects, including protected content.
                    markers[name] = {'count': len(nodes), 'hash': sha(b'\x00'.join(canon(n) for n in nodes))}
            item['markers'] = markers
            item['complex_field_text'] = field_text_hash(tree)
        parts[i.filename] = item
    return parts


def snapshot(path):
    with zipfile.ZipFile(path) as z:
        return {'file': str(path), 'sha256': file_hash(path), 'parts': inventory(z),
                'limitations': 'Inventory only; not a proof of native add-in semantics, rendering or safety.'}


def compare(a, b):
    sa, sb = snapshot(a), snapshot(b)
    x, y = sa['parts'], sb['parts']
    changed = []
    for name in sorted(set(x) & set(y)):
        if x[name]['sha256'] == y[name]['sha256']:
            continue
        m, n = x[name].get('markers', {}), y[name].get('markers', {})
        changed.append({'part': name,
                        'structure_same_ignoring_w_t_text': (x[name]['structure_ignoring_w_t_text'] == y[name]['structure_ignoring_w_t_text']) if 'structure_ignoring_w_t_text' in x[name] and 'structure_ignoring_w_t_text' in y[name] else None,
                        'changed_markers': {k: {'before': m.get(k), 'after': n.get(k)} for k in sorted(set(m)|set(n)) if m.get(k) != n.get(k)},
                        'complex_field_text_same': x[name].get('complex_field_text') == y[name].get('complex_field_text') if 'complex_field_text' in x[name] else None})
    return {'before': {'file': str(a), 'sha256': sa['sha256']}, 'after': {'file': str(b), 'sha256': sb['sha256']},
            'added_parts': sorted(set(y)-set(x)), 'removed_parts': sorted(set(x)-set(y)), 'changed_parts': changed,
            'limitations': 'Differences are review signals; equal fingerprints are not a native/visual verification.'}


def guard_package(z, infos):
    names = [i.filename.lower() for i in infos]
    if any('vbaproject' in n or '_xmlsignatures' in n or 'origin.sigs' in n for n in names):
        raise ValueError('Signed or macro-containing package is not supported for replacement.')
    content_types = z.read('[Content_Types].xml').lower()
    if b'macroenabled' in content_types or b'digital-signature' in content_types:
        raise ValueError('Signed or macro-enabled package is not supported for replacement.')
    if 'word/settings.xml' in [i.filename for i in infos]:
        settings = parse(z.read('word/settings.xml'))
        if settings.find('.//'+W+'documentProtection') is not None or settings.find('.//'+W+'writeProtection') is not None:
            raise ValueError('Document protection present; use the authorized native workflow.')


def target_text(tree, old):
    body = tree.find(W+'body')
    if tree.tag != W+'document' or body is None:
        raise ValueError('Unsupported main document structure/namespace.')
    # Search all paragraphs, including in tables/controls; ambiguous occurrences are refused.
    matches = []
    for p in tree.iter(W+'p'):
        text = ''.join(t.text or '' for t in p.iter(W+'t'))
        if old in text:
            matches.append((p, text.count(old)))
    if len(matches) != 1 or matches[0][1] != 1:
        raise ValueError('Expected exactly one literal paragraph occurrence; found zero or ambiguous matches.')
    p = matches[0][0]
    if p.getparent() is not body:
        raise ValueError('Only direct body paragraphs are supported.')
    # Allow only pPr and r; allow only rPr and t in every run. Never touch mixed objects.
    if any(c.tag not in (W+'pPr', W+'r') for c in p):
        raise ValueError('Complex target paragraph (field/control/range/link/revision or other object).')
    if any(c.tag not in (W+'rPr', W+'t') for r in p.findall(W+'r') for c in r):
        raise ValueError('Complex target run.')
    # Reject paragraph property changes, range markers and protected content anywhere in target.
    if any(n.tag in {W+k for k in ('pPrChange','rPrChange','ins','del','moveFrom','moveTo','fldChar','fldSimple','instrText','sdt','bookmarkStart','bookmarkEnd','commentRangeStart','commentRangeEnd','permStart','permEnd')} for n in p.iter()):
        raise ValueError('Protected or revised target paragraph.')
    # Refuse ranges/fields that started in an earlier paragraph and enclose this paragraph.
    depth = 0
    ranges = set()
    start_end = {W+'bookmarkStart':'bookmark', W+'bookmarkEnd':'bookmark',
                 W+'commentRangeStart':'comment', W+'commentRangeEnd':'comment',
                 W+'permStart':'permission', W+'permEnd':'permission',
                 W+'moveFromRangeStart':'moveFrom', W+'moveFromRangeEnd':'moveFrom',
                 W+'moveToRangeStart':'moveTo', W+'moveToRangeEnd':'moveTo'}
    start_tags = {W+k for k in ('bookmarkStart','commentRangeStart','permStart','moveFromRangeStart','moveToRangeStart')}
    for n in tree.iter():
        if n is p:
            if depth or ranges:
                raise ValueError('Target is within an earlier open field or protected range.')
            break
        if n.tag == W+'fldChar':
            kind = n.get(W+'fldCharType')
            depth += 1 if kind == 'begin' else -1 if kind == 'end' else 0
        if n.tag in start_end:
            key = (start_end[n.tag], n.get(W+'id'))
            if n.tag in start_tags:
                ranges.add(key)
            else:
                ranges.discard(key)
    ts = [n for n in p.iter(W+'t') if old in (n.text or '')]
    if len(ts) != 1 or ts[0].text.count(old) != 1:
        raise ValueError('Match spans runs; use native Word or a verified run-aware editor.')
    # str.count does not count overlaps; refuse overlapping literal occurrences too.
    if ts[0].text.find(old) != ts[0].text.rfind(old):
        raise ValueError('Overlapping occurrences are ambiguous.')
    return ts[0]


def replace(src, dst, old, new):
    if src.suffix.lower() != '.docx' or dst.suffix.lower() != '.docx':
        raise ValueError('Replacement supports .docx only.')
    if src.resolve() == dst.resolve() or dst.exists() or dst.is_symlink():
        raise ValueError('Output must be a new path; overwrite refused.')
    if not old or not new or old == new or any(c in old+new for c in '\r\n\t'):
        raise ValueError('Use different, nonempty single-line literal strings without tabs.')
    created = False
    try:
        with zipfile.ZipFile(src) as z:
            infos = check_zip(z)
            guard_package(z, infos)
            tree = parse(z.read(MAIN))
            invariant = structural_hash(tree)
            protected = field_text_hash(tree)
            node = target_text(tree, old)
            node.text = node.text.replace(old, new, 1)
            if node.text != node.text.strip():
                node.set(XML_SPACE, 'preserve')
            if structural_hash(tree) != invariant or field_text_hash(tree) != protected:
                raise ValueError('Structural invariant failed.')
            updated = ET.tostring(tree.getroottree(), encoding='UTF-8', xml_declaration=True)
            if structural_hash(parse(updated)) != invariant:
                raise ValueError('Serialized XML failed structural invariant.')
            with dst.open('xb') as f:
                created = True
                with zipfile.ZipFile(f, 'w') as out:
                    out.comment = z.comment
                    for i in infos:
                        out.writestr(copy.copy(i), updated if i.filename == MAIN else z.read(i))
        result = compare(src, dst)
        if result['added_parts'] or result['removed_parts'] or [c['part'] for c in result['changed_parts']] != [MAIN]:
            raise ValueError('Unexpected package changes.')
        change = result['changed_parts'][0]
        if not change['structure_same_ignoring_w_t_text'] or not change['complex_field_text_same'] or change['changed_markers']:
            raise ValueError('Unexpected structure or protected object changes.')
        result['replacement_status'] = 'PASS_LIMITED_TEXT_INVARIANT; visual and native Word verification still required'
        return result
    except BaseException:
        if created:
            dst.unlink(missing_ok=True)
        raise


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='operation', required=True)
    s = sub.add_parser('snapshot'); s.add_argument('file', type=Path)
    c = sub.add_parser('compare'); c.add_argument('before', type=Path); c.add_argument('after', type=Path)
    r = sub.add_parser('replace'); r.add_argument('before', type=Path); r.add_argument('after', type=Path); r.add_argument('--old', required=True); r.add_argument('--new', required=True)
    a = p.parse_args()
    try:
        result = snapshot(a.file) if a.operation == 'snapshot' else compare(a.before, a.after) if a.operation == 'compare' else replace(a.before, a.after, a.old, a.new)
        print(json.dumps(result, indent=2, ensure_ascii=True))
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile, ET.LxmlError) as e:
        print(f'Error: {e}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
