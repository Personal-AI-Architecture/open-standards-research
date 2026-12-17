import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from scripts import library as lib


class LibraryTest(unittest.TestCase):
    def setUp(self):
        root = Path.cwd()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        shutil.copytree(root, tmp.name, dirs_exist_ok=True, ignore=shutil.ignore_patterns('.git', '__pycache__'))
        os.chdir(tmp.name)
        self.addCleanup(os.chdir, root)
        self.path = Path('technologies/polar.md')
        self.record = yaml.safe_load(self.path.read_text().split('---\n')[1])

    def test_invalid_metadata(self):
        for field, value in [('id', 'Bad ID'), ('last_reviewed', '2026-02-30'),
                             ('types', ['invalid']), ('sources', [])]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                lib.validate(dict(self.record, **{field: value}))

    def test_unsupported_evidence(self):
        case = self.record['use_cases'][0]
        for edit in [dict(evidence=['missing']), dict(research_status='validated'),
                     dict(research_status='production-proven')]:
            with self.assertRaises(ValueError):
                lib.validate(dict(self.record, use_cases=[dict(case, **edit)]))

    def test_validated_report_requires_nonblank_url(self):
        report = {'id': 'trial', 'url': '../experiments/trial.md'}
        self.record['sources'].append(report)
        case = self.record['use_cases'][0]
        case.update(research_status='validated', evidence=['trial'], report='trial',
                    criteria='A cancelled reservation restores the balance.', outcome='passed')
        lib.validate(self.record)
        for url in ('', ' \t '):
            report['url'] = url
            with self.subTest(url=url), self.assertRaisesRegex(ValueError, 'trial'):
                lib.validate(self.record)

    def test_all_sources_require_url_strings(self):
        for fields in ({}, {'url': None}, {'url': 42}, {'url': ' '}):
            sources = self.record['sources'] + [{'id': 'uncited', **fields}]
            with self.subTest(fields=fields), self.assertRaisesRegex(ValueError, 'uncited'):
                lib.validate(dict(self.record, sources=sources))

    def test_duplicate_id(self):
        shutil.copy(self.path, 'technologies/copy.md')
        with self.assertRaises(ValueError):
            lib.render()

    def test_broken_link(self):
        Path('README.md').write_text('[missing](absent.md)')
        with self.assertRaises(ValueError):
            lib.check_links()

    def test_blank_link_destination(self):
        for url in ('', ' \t '):
            Path('README.md').write_text(f'[report]({url})')
            with self.subTest(url=url), self.assertRaisesRegex(ValueError, 'README.md'):
                lib.check_links()

    def test_missing_anchor(self):
        Path('standards-and-frameworks.md').write_text('empty')
        with self.assertRaises(ValueError):
            lib.check_links()

    def test_missing_record(self):
        self.path.unlink()
        with self.assertRaises(ValueError):
            lib.render()

    def test_drift(self):
        Path('catalog.md').write_text('stale')
        result = subprocess.run([sys.executable, 'scripts/library.py', 'check'], capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b'Stale output', result.stderr)

    def test_two_categories(self):
        path = Path('technologies/example.md')
        path.write_text(Path('templates/technology.md').read_text().replace(
            '[tools-connections]', '[tools-connections, memory-storage]'))
        out = lib.render()
        for p, text in out.items():
            p.write_text(text)
        self.assertEqual(out, lib.render())
        for cat in ['tools-connections', 'memory-storage']:
            self.assertIn('technologies/example.md', Path('categories', cat+'.md').read_text())
        rows = json.loads(Path('generated/catalog.json').read_text())['records']
        self.assertEqual(sum(r['id'] == 'example' for r in rows), 1)

    def test_separate_uses(self):
        rows = json.loads(Path('generated/catalog.json').read_text())['records']
        for key in ['stripe', 'docker']:
            row = next(r for r in rows if r['id'] == key)
            self.assertEqual(len({u['braindrive_status'] for u in row['use_cases']}), 2)

    def test_directory_validation(self):
        for edit in [dict(section='sponsored'), dict(steward='  '), dict(terms='a|b'),
                     dict(portability='one\ntwo')]:
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                lib.validate(dict(self.record, directory={**self.record['directory'], **edit}))
        with self.assertRaisesRegex(ValueError, 'require sources'):
            lib.validate(dict(self.record, sources=[], gap='needs sources',
                              directory={**self.record['directory'], 'section': 'standards'}))

    def test_open_directory_and_complete_catalog(self):
        out = lib.render()
        data = json.loads(out[Path('generated/catalog.json')])['records']
        public = out[Path('directory.md')]
        full = out[Path('catalog.md')]
        for d in data:
            link = f"]({d['path']})"
            self.assertEqual(public.count(link), int(d['directory']['section'] in lib.OPEN_SECTIONS))
            self.assertEqual(full.count(link), 1 + len(d['use_cases']))
        self.assertNotIn('1Password', public)
        self.assertIn('Thou (Block)', public.split('## Emerging open specifications')[1]
                      .split('## Open-source implementations')[0])
        self.assertIn('Proprietary service, MIT SDKs †', full)
        self.assertIn('directory classification', out[Path('review.md')])

    def test_catalog_and_topics_order(self):
        out = lib.render()
        data = json.loads(out[Path('generated/catalog.json')])['records']
        order = ['standards', 'emerging', 'implementations', 'alternatives', 'pending']
        expected = sorted(data, key=lambda d: (order.index(d['directory']['section']), d['name'].casefold()))
        self.assertEqual([d['id'] for d in data], [d['id'] for d in expected])
        for cat in [None, *lib.VOC['categories']]:
            path = Path('categories', cat + '.md') if cat else Path('catalog.md')
            records = [d for d in expected if not cat or cat in d['categories']]
            positions = [out[path].index(d['path']) for d in records]
            self.assertEqual(positions, sorted(positions), cat)
            if '1password' in [d['id'] for d in records]:
                self.assertLess(out[path].index('## Commercial and proprietary alternatives'),
                                out[path].index('1Password'))

    def test_legacy_record_without_section_stays_out_of_directory(self):
        del self.record['directory']
        self.path.write_text('---\n' + yaml.safe_dump(self.record) + '---\n<!-- view -->\n<!-- end -->')
        out = lib.render()
        self.assertNotIn('technologies/polar.md', out[Path('directory.md')])
        self.assertIn('technologies/polar.md', out[Path('catalog.md')].split('## Pending classification')[1])
