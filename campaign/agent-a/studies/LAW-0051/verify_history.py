"""Compare the plain exported files to both public study trees, offline."""
from pathlib import Path
import csv
from hashlib import sha256
import subprocess
import tempfile
import shutil
import os

with open('revisions.csv', newline='') as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 25 and {r['stage'] for r in rows} == {'freeze', 'score'}
for stage, count, tree in [('freeze', 7, '48d0731f3867715b4ba7af1725fea5457820f98e'),
                           ('score', 18, '57986c4bfde30672a5dad6eb181620ea57aa46fc')]:
    files = [r for r in rows if r['stage'] == stage]
    assert len(files) == len({r['path'] for r in files}) == count
    assert len({r['public_commit'] for r in files}) == 1
    with tempfile.TemporaryDirectory() as tmp:
        env = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1')
        def git(*args):
            return subprocess.check_output(['git', *args], cwd=tmp, env=env, text=True).strip()
        git('init', '-q', '--object-format=sha1')
        for r in files:
            path = Path(r['path'])
            assert path.name == r['path'] and path.is_file() and not path.is_symlink()
            assert r['study_tree'] == tree and sha256(path.read_bytes()).hexdigest() == r['sha256']
            shutil.copyfile(path, Path(tmp) / path)
        git('add', '--force', '.')
        assert git('write-tree') == tree
    print(stage, count, 'files verified against study tree', tree)
