"""Exercise the real shell helpers against a deterministic GitHub CLI boundary."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/manage-review/scripts'


class ReviewHelpersTest(unittest.TestCase):
    def test_snapshot_and_current_head_filter(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            gh = root / 'gh'
            gh.write_text('''#!/usr/bin/env python3
import json, sys
args = sys.argv[1:]
if args[:2] == ['repo', 'view']:
    print('example/project' if 'nameWithOwner' in args else 'https://github.com/example/project')
elif args[:2] == ['pr', 'view']:
    print(json.dumps({'number': 7, 'headRefOid': 'current', 'reviewDecision': 'APPROVED'}))
elif 'graphql' in args:
    print(json.dumps([{'data': {'repository': {'pullRequest': {'reviewThreads': {'nodes': [], 'pageInfo': {'hasNextPage': False, 'endCursor': None}}}}}}]))
else:
    records = [
        {'user': {'login': 'reviewer'}, 'commit_id': 'old', 'submitted_at': '2026-09-14T12:00:00Z', 'created_at': '2026-09-14T12:00:00Z'},
        {'user': {'login': 'reviewer'}, 'commit_id': 'current', 'submitted_at': '2026-09-14T09:00:00Z', 'created_at': '2026-09-14T09:00:00Z'}
    ]
    if '--paginate' not in args:
        sys.exit('REST reads must paginate')
    print(json.dumps([records] if '--slurp' in args else records))
''')
            gh.chmod(0o755)
            env = dict(os.environ, PATH=f'{root}:{os.environ["PATH"]}', GITHUB_REPOSITORY='example/project')
            result = subprocess.run(['/bin/bash', str(SCRIPTS / 'pr-current-cycle-signals.sh'),
                                     '2026-09-14T10:00:00Z', '7', 'current', 'reviewer'],
                                    env=env, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertEqual([r['commit_id'] for r in data['currentCycle']['reviews']], ['current'])
            self.assertEqual([r['commit_id'] for r in data['currentCycle']['reviewComments']], ['current'])
            self.assertEqual(len(data['reviews']), 2, 'Keep older raw evidence for triage')
            self.assertEqual(len(data['currentCycle']['reactions']), 1)


if __name__ == '__main__':
    unittest.main()
