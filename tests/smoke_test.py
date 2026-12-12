#!/usr/bin/env python3
"""Offline smoke tests on synthetic fixtures, not real Word or Claude sessions."""
import csv
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUARD = ROOT/'skills/docx-precision-editor/scripts/docx_guard.py'
STATS = ROOT/'skills/performance-benchmarking/scripts/summarize_runs.py'
NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
CT = '''<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>'''
RELS = '''<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'''
FIELD = '''<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> ADDIN ZOTERO_ITEM CSL_CITATION example </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>(Example, 2020)</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'''
PLAIN = '<w:p><w:pPr><w:pStyle w:val="Normal"/></w:pPr><w:r><w:rPr><w:b/></w:rPr><w:t>Original sentence.</w:t></w:r></w:p>'


def run(*args):
    return subprocess.run([sys.executable, *map(str,args)],capture_output=True,text=True)


def fixture(path, body, settings=None):
    doc=f'<?xml version="1.0" encoding="UTF-8"?><w:document xmlns:w="{NS}"><w:body>{body}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/></w:sectPr></w:body></w:document>'
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', CT)
        z.writestr('_rels/.rels', RELS)
        z.writestr('word/document.xml', doc)
        if settings is not None:
            z.writestr('word/settings.xml', f'<w:settings xmlns:w="{NS}">{settings}</w:settings>')
    return path


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.p=Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def ok(self, result):
        self.assertEqual(result.returncode,0,result.stderr+result.stdout)
    def test_guard_unique_edit_preserves_field_and_parts(self):
        src=fixture(self.p/'a.docx', PLAIN+FIELD)
        dst=self.p/'b.docx'; before=hashlib.sha256(src.read_bytes()).digest()
        r=run(GUARD,'replace',src,dst,'--old','Original sentence.','--new','Revised sentence.'); self.ok(r)
        report=json.loads(r.stdout)
        self.assertEqual([x['part'] for x in report['changed_parts']],['word/document.xml'])
        self.assertTrue(report['changed_parts'][0]['structure_same_ignoring_w_t_text'])
        self.assertTrue(report['changed_parts'][0]['complex_field_text_same'])
        self.assertEqual(report['changed_parts'][0]['changed_markers'],{})
        self.assertEqual(hashlib.sha256(src.read_bytes()).digest(),before)
        with zipfile.ZipFile(dst) as z: self.assertIn(b'Revised sentence.',z.read('word/document.xml'))
        self.assertNotEqual(run(GUARD,'replace',src,dst,'--old','Original sentence.','--new','Different.').returncode,0)
    def test_guard_rejects_ambiguous(self):
        src=fixture(self.p/'a.docx',PLAIN+PLAIN)
        dst=self.p/'b.docx'; r=run(GUARD,'replace',src,dst,'--old','Original sentence.','--new','Changed.')
        self.assertNotEqual(r.returncode,0); self.assertFalse(dst.exists())
    def test_guard_rejects_field_and_multirun(self):
        src=fixture(self.p/'a.docx',FIELD+'<w:p><w:r><w:t>Across </w:t></w:r><w:r><w:t>runs</w:t></w:r></w:p>')
        for target in ('(Example, 2020)','Across runs'):
            dst=self.p/'b.docx'; r=run(GUARD,'replace',src,dst,'--old',target,'--new','Changed.')
            self.assertNotEqual(r.returncode,0); self.assertFalse(dst.exists())
    def test_guard_rejects_spanning_field(self):
        src=fixture(self.p/'a.docx','<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText> REF x </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r></w:p>'+PLAIN+'<w:p><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
        dst=self.p/'b.docx'; self.assertNotEqual(run(GUARD,'replace',src,dst,'--old','Original sentence.','--new','Changed.').returncode,0); self.assertFalse(dst.exists())
    def test_guard_rejects_protection(self):
        src=fixture(self.p/'a.docx',PLAIN,'<w:documentProtection w:enforcement="1"/>')
        dst=self.p/'b.docx'; self.assertNotEqual(run(GUARD,'replace',src,dst,'--old','Original sentence.','--new','Changed.').returncode,0); self.assertFalse(dst.exists())
    def test_compare_reports_lost_field(self):
        a=fixture(self.p/'a.docx',PLAIN+FIELD); b=fixture(self.p/'b.docx',PLAIN+'<w:p><w:r><w:t>(Example, 2020)</w:t></w:r></w:p>')
        r=run(GUARD,'compare',a,b); self.ok(r); changes=json.loads(r.stdout)['changed_parts'][0]
        self.assertIn('fldChar',changes['changed_markers']); self.assertFalse(changes['complex_field_text_same'])
    def test_installer_preview_skip_upgrade_backup(self):
        def cmd(*extra): return run(ROOT/'install.py','--scope','project','--project-path',self.p,*extra)
        self.ok(cmd('--upgrade','--dry-run')); self.assertFalse((self.p/'.claude').exists())
        self.ok(cmd()); target=self.p/'.claude/skills'; self.assertEqual(len(list(target.iterdir())),44)
        for skill in ('paper', 'report', 'preflight'):
            self.assertTrue((target/skill/'SKILL.md').is_file(), skill)
        custom=target/'unsika-thesis/custom.txt'; custom.write_text('keep'); unrelated=target/'unrelated'; unrelated.mkdir(); (unrelated/'keep').write_text('keep')
        self.ok(cmd()); self.assertTrue(custom.exists())
        self.ok(cmd('--upgrade','--replace-conflicts')); self.assertFalse(custom.exists()); self.assertTrue((unrelated/'keep').exists())
        backups=list((self.p/'.claude/research-toolkit-backups').glob('*/unsika-thesis/custom.txt'))
        self.assertEqual(len(backups),1); self.assertEqual(backups[0].read_text(),'keep')
    def test_installer_preserves_unmanaged_paper_and_report(self):
        def cmd(*extra): return run(ROOT/'install.py','--scope','project','--project-path',self.p,*extra)
        target = self.p/'.claude/skills'
        for name in ('paper', 'report'):
            (target/name).mkdir(parents=True)
            (target/name/'SKILL.md').write_text('Existing standalone skill', encoding='utf-8')
        preview = cmd('--upgrade', '--dry-run'); self.ok(preview)
        for name in ('paper', 'report'):
            self.assertIn(f'SKIP CONFLICT: {name}', preview.stdout)
        self.ok(cmd('--upgrade'))
        for name in ('paper', 'report'):
            self.assertEqual((target/name/'SKILL.md').read_text(encoding='utf-8'), 'Existing standalone skill')
        self.ok(cmd('--upgrade', '--replace-conflicts'))
        for name in ('paper', 'report'):
            self.assertEqual((target/name/'SKILL.md').read_bytes(), (ROOT/'skills'/name/'SKILL.md').read_bytes())
            backups = list((self.p/'.claude/research-toolkit-backups').glob(f'*/{name}/SKILL.md'))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(encoding='utf-8'), 'Existing standalone skill')
        later = cmd('--upgrade', '--dry-run'); self.ok(later)
        for name in ('paper', 'report'):
            self.assertIn(f'UPGRADE: {name}', later.stdout)

    def test_statistics_retains_missing_counts_and_rejects_duplicates(self):
        f=self.p/'runs.csv'; f.write_text('scenario,run_id,latency\nA,1,10\nA,2,20\nA,3,\n',encoding='utf-8')
        r=run(STATS,f,'--group','scenario','--metrics','latency'); self.ok(r)
        metric=json.loads(r.stdout)['groups'][0]['metrics']['latency']; self.assertEqual(metric['median'],15); self.assertEqual(metric['missing'],1)
        f.write_text('scenario,run_id,latency\nA,1,10\nA,1,20\n'); self.assertNotEqual(run(STATS,f,'--group','scenario','--metrics','latency').returncode,0)

if __name__=='__main__': unittest.main(verbosity=2)
