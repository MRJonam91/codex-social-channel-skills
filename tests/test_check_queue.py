import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / 'skills/codex-x/scripts/check_queue.py'
SLOT = '2026-12-01T19:00:00+01:00'
POST = {'slot': SLOT, 'text': 'Guida locale\n\n#Gioco #TCG #Citta'}


class QueueCheckTest(unittest.TestCase):
    def run_check(self, expected, observed):
        with tempfile.TemporaryDirectory() as folder:
            paths = [Path(folder) / name for name in ('expected.json', 'observed.json')]
            for path, content in zip(paths, (expected, observed)):
                path.write_text(json.dumps(content), encoding='utf-8')
            result = subprocess.run(
                [sys.executable, str(SCRIPT), *map(str, paths)],
                capture_output=True, text=True, encoding='utf-8',
            )
            self.assertTrue(result.stdout, result.stderr)
        return result.returncode, json.loads(result.stdout)

    def snapshot(self, *posts, account='@fan'):
        return {'account': account, 'timezone': 'Europe/Rome', 'posts': posts}

    def test_verified_post_keeps_scope_and_optional_fields(self):
        planned = dict(POST, asset_ids=['photo-7'], place='Torino')
        observed = dict(planned, text=POST['text'].replace('\n', '\r\n') + ' ')
        status, result = self.run_check(self.snapshot(planned), self.snapshot(observed, account='@Fan'))
        self.assertEqual(status, 0)
        self.assertEqual(result, {'verified': 1, 'issues': []})

    def test_catches_autocompleted_hashtag(self):
        changed = dict(POST, text=POST['text'].replace('#TCG', '#TCG桜華'))
        status, result = self.run_check(self.snapshot(POST), self.snapshot(changed))
        self.assertEqual(status, 1)
        self.assertEqual(result['issues'], [{'slot': SLOT, 'kind': 'mismatch', 'field': 'text'}])

    def test_duplicate_is_not_verified(self):
        status, result = self.run_check(self.snapshot(POST), self.snapshot(POST, POST))
        self.assertEqual(status, 1)
        self.assertEqual(result['verified'], 0)
        self.assertEqual(result['issues'], [{'slot': SLOT, 'kind': 'duplicate', 'count': 2}])

    def test_utc_and_local_offsets_can_represent_the_same_slot(self):
        utc_post = dict(POST, slot='2026-12-01T18:00:00Z')
        status, result = self.run_check(self.snapshot(POST), self.snapshot(utc_post))
        self.assertEqual(status, 0)
        self.assertEqual(result, {'verified': 1, 'issues': []})

    def test_rejects_wrong_actor_and_unverifiable_attachment(self):
        status, result = self.run_check(self.snapshot(POST), self.snapshot(POST, account='@other'))
        self.assertEqual(status, 1)
        self.assertEqual(result['issues'], [{'kind': 'mismatch', 'field': 'account'}])
        status, result = self.run_check(self.snapshot(dict(POST, asset_ids=['photo-7'])), self.snapshot(POST))
        self.assertEqual(status, 1)
        self.assertEqual(result['issues'], [{'slot': SLOT, 'kind': 'unverified', 'field': 'asset_ids'}])

    def test_moved_slot_is_visible_as_missing_and_unexpected(self):
        moved = dict(POST, slot='2026-12-01T20:00:00+01:00')
        status, result = self.run_check(self.snapshot(POST), self.snapshot(moved))
        self.assertEqual(status, 1)
        self.assertEqual(result['issues'], [
            {'slot': SLOT, 'kind': 'missing'},
            {'slot': moved['slot'], 'kind': 'unexpected'},
        ])
