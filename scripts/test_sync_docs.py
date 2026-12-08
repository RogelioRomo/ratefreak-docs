import contextlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('sync_docs', Path(__file__).with_name('sync-docs.py'))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'site'
        self.source = Path(self.tmp.name) / 'app'
        self.docs = self.root / 'src/content/docs'
        self.docs.mkdir(parents=True)
        self.source.mkdir()
        self.git('init', '-q')
        self.git('config', 'user.name', 'Docs test')
        self.git('config', 'user.email', 'docs-test@example.invalid')
        (self.source / 'docs/adr').mkdir(parents=True)
        (self.source / 'README.md').write_text('# Guide\n\n[Mutable](https://github.com/example/app/blob/main/evidence.md)\n[Missing](retired.md)\n')
        (self.source / 'evidence.md').write_text('# Evidence\n')
        (self.source / 'docs/adr/0001.md').write_text('# First decision\n')
        self.git('add', '.')
        self.git('commit', '-qm', 'Fixture')
        self.revision = self.git('rev-parse', 'HEAD')
        (self.root / 'docs-sources.json').write_text(json.dumps({
            'repository': 'https://github.com/example/app',
            'architectureDirectory': 'docs/adr',
            'pages': [{'source': 'README.md', 'route': 'development/guide', 'title': 'Guide', 'description': 'Fixture'}],
        }))

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.source), *args], text=True).strip()

    def run_sync(self):
        with patch.object(sync, 'ROOT', self.root), patch.object(sync, 'DOCS', self.docs), patch.object(sys, 'argv', ['sync-docs.py', '--source', str(self.source)]), contextlib.redirect_stdout(io.StringIO()):
            sync.main()

    def test_pins_mutable_evidence_and_explains_missing_source(self):
        self.run_sync()
        text = (self.docs / 'development/guide.md').read_text()
        self.assertIn(f'/blob/{self.revision}/evidence.md', text)
        self.assertNotIn('/blob/main/', text)
        self.assertNotIn(f'/blob/{self.revision}/retired.md', text)
        self.assertIn(f'/README.md#L4', text)
        self.assertIn('`retired.md`', text)
        self.assertIn('not present', text)

    def test_untracked_adr_is_rejected_before_writing(self):
        (self.source / 'docs/adr/untracked.md').write_text('# Untracked decision\n')
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.run_sync()
        self.assertEqual(list(self.docs.rglob('*.md')), [])

    def test_site_note_preserves_retired_section_destination_after_refresh(self):
        manifest_path = self.root / 'docs-sources.json'
        manifest = json.loads(manifest_path.read_text())
        note = ('## Downloaded release bundles\n\n'
                '> Documentation site note: Use [online downloads](#online-release-downloads).')
        manifest['pages'][0]['siteNote'] = note
        manifest_path.write_text(json.dumps(manifest))
        self.run_sync()
        self.run_sync()
        text = (self.docs / 'development/guide.md').read_text()
        self.assertEqual(text.count(note), 1)
        self.assertIn('Source snapshot:', text)
        self.assertIn('[Mutable]', text)

    def test_authored_architecture_index_cannot_be_overwritten(self):
        index = self.docs / 'architecture/index.md'
        index.parent.mkdir()
        index.write_text('Authored index\n')
        (self.source / 'docs/adr/index.md').write_text('# Source index\n')
        self.git('add', '.')
        self.git('commit', '-qm', 'Add index')
        with self.assertRaisesRegex(ValueError, 'authored'):
            self.run_sync()
        self.assertEqual(index.read_text(), 'Authored index\n')
        self.assertFalse((self.docs / 'development/guide.md').exists())

    def test_duplicate_route_is_rejected(self):
        manifest_path = self.root / 'docs-sources.json'
        manifest = json.loads(manifest_path.read_text())
        manifest['pages'].append({**manifest['pages'][0], 'source': 'evidence.md'})
        manifest_path.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            self.run_sync()


if __name__ == '__main__':
    unittest.main()
