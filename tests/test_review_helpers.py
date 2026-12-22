"""Exercise the real shell helpers against a deterministic GitHub CLI boundary."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'plugins/review/skills/manage-review/scripts'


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
    if '--paginate' not in args or '--slurp' not in args:
        sys.exit('Thread reads must paginate')
    print(json.dumps([{'data': {'repository': {'pullRequest': {'reviewThreads': {
        'nodes': [{'id': thread_id, 'comments': {'nodes': [], 'pageInfo': {'hasNextPage': True}}}],
        'pageInfo': {'hasNextPage': more, 'endCursor': thread_id}
    }}}}} for thread_id, more in [('first', True), ('second', False)]]))
else:
    records = [
        {'user': {'login': 'reviewer'}, 'commit_id': 'old', 'submitted_at': '2026-09-14T12:00:00Z', 'created_at': '2026-09-14T12:00:00Z'},
        {'user': {'login': 'reviewer'}, 'commit_id': 'current', 'submitted_at': '2026-09-14T09:00:00Z', 'created_at': '2026-09-14T09:00:00Z'}
    ]
    if '--paginate' not in args:
        sys.exit('REST reads must paginate')
    print(json.dumps([[records[0]], [records[1]]] if '--slurp' in args else records))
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
            self.assertEqual([t['id'] for t in data['reviewThreads']], ['first', 'second'])
            self.assertTrue(data['reviewThreads'][0]['comments']['pageInfo']['hasNextPage'],
                            'Preserve the signal that a thread has additional comments')
            snapshot = subprocess.run(['/bin/bash', str(SCRIPTS / 'pr-review-snapshot.sh'), '7'],
                                      env=dict(env, SYMPHONY_ISSUE_IDENTIFIER='EXAMPLE-7'),
                                      text=True, capture_output=True)
            self.assertEqual(snapshot.returncode, 0, snapshot.stderr)
            self.assertEqual(json.loads(snapshot.stdout)['issueIdentifier'], 'EXAMPLE-7')


if __name__ == '__main__':
    unittest.main()
