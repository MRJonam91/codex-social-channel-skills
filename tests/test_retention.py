import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / 'skills/codex-youtube/scripts/retention.py'


class RetentionTest(unittest.TestCase):
    def run_csv(self, csv_text, *options):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'studio.csv'
            source.write_text(csv_text, encoding='utf-8-sig')
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(source), *options],
                text=True, encoding='utf-8', capture_output=True,
            )

    def test_italian_csv_and_short_seconds_axis(self):
        result = self.run_csv('tempo;pubblico\n0;110,5\n15;80,0\n30;71,5\n45;61,5\n',
                              '--axis', 'seconds', '--delimiter', ';')
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data['opening_window'], {'position': 30, 'drop_pp': 39})
        self.assertEqual(data['largest_drops'][0]['at_seconds'], 15)

    def test_zero_and_unknown_duration(self):
        result = self.run_csv('pos,watch\n0,0\n10,0\n50,100\n100,0\n', '--axis', 'percent')
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data['start_pp'], 0)
        self.assertEqual(data['opening_window']['drop_pp'], 0)
        self.assertIsNone(data['largest_drops'][0]['at_seconds'])

    def test_percentage_axis_with_duration_and_ratio(self):
        result = self.run_csv('pos,watch\n0,1.05\n25,0.80\n100,0.40\n', '--axis', 'percent',
                              '--duration', '60', '--values', 'ratio')
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data['opening_window'], {'position': 25, 'drop_pp': 25})
        self.assertEqual(data['largest_drops'][0]['at_seconds'], 60)

    def test_rejects_duplicate_positions(self):
        result = self.run_csv('pos,watch\n0,100\n5,20\n5,10\n', '--axis', 'seconds')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('posizioni crescenti', result.stderr)
