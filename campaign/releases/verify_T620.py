"""Verify publication through T620 and G654 from a staged or committed checkout."""
from collections import Counter
import csv
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

sys.dont_write_bytecode = True
from replay_T620 import rows, verify

RELEASE = Path('campaign/releases')
AGENT = Path('campaign/agent-a')
MANIFEST = RELEASE / 'B232.csv'


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


def allocation():
    lanes = {}
    names = set()
    for number in range(218, 233):
        folder = AGENT / 'releases' if number < 221 else RELEASE
        group = rows(folder / f'B{number}.csv')
        if number == 232:
            group=group[:3]
            assert [r['canonical_id'] for r in group]==['T618','T619','T620']
        elif number == 231:
            assert len(group) == 5
            assert [r['canonical_id'] for r in group] == ['T613', 'T614', 'T615', 'T616', 'T617']
        else:
            assert len(group) == 5
        if number == 230:
            assert [r['canonical_id'] for r in group] == ['G653', 'G654', 'T611', 'T610', 'T612']
        for r in group:
            lane, name = r['lane_id'], r['canonical_id']
            assert r['batch'] == f'B{number}' and lane not in lanes and name not in names
            names.add(name)
            lanes[lane] = r
    assert names == {f'T{i}' for i in range(570, 621)} | {f'G{i}' for i in range(633, 655)}
    for owner, sims, retro in [('Agent A', 37, 9), ('Agent B', 13, 14)]:
        kinds = Counter(r['kind'] for r in lanes.values() if r['owner'] == owner)
        assert kinds == {'executed simulation': sims, 'retrospective measurement comparison': retro}

    portfolio = rows(AGENT / 'releases/portfolio.csv')[:47]
    a_ids = {lane for lane, r in lanes.items() if r['owner'] == 'Agent A'}
    assert len(portfolio) == 47
    assert {p['lane_id'] for p in portfolio} == a_ids | {'LAW-0014'}
    for p in portfolio:
        if p['lane_id'] == 'LAW-0014':
            assert p['evidence_kind'] == 'acquisition-ready proposal' and not p['canonical_experiment']
            continue
        r = lanes[p['lane_id']]
        for key, field in [('canonical_id', 'canonical_experiment'), ('kind', 'evidence_kind'),
                           ('archive', 'original_archive'), ('archive_sha256', 'archive_sha256'),
                           ('issue', 'family_issue'), ('batch', 'group')]:
            assert r[key] == p[field], (p['lane_id'], field)
    b_ids = {lane for lane, r in lanes.items() if r['owner'] == 'Agent B'}
    assert b_ids == {f'PROBE-{i:04d}' for i in range(1, 29)} - {'PROBE-0006', 'PROBE-0019'} | {'PROBE-0031'}
    proposal = rows(Path('campaign/agent-b/releases/proposals.csv'))[0]
    assert (proposal['lane_id'], proposal['owner'], proposal['status'], proposal['canonical_experiment']) == (
        'PROBE-0019', 'Agent B', 'acquisition-ready proposal', '')
    print('73 distinct T/G experiments plus two separate proposals. Agent A 47, Agent B 28.')
    return lanes['LAW-0056']


def history(r, tag, issue):
    lane = r['lane_id']
    folder = AGENT / 'studies' / lane
    original = AGENT / 'archives' / (lane + '.zip')
    assert (r['owner'], r['canonical_id'], r['kind']) == ('Agent A', tag, 'executed simulation')
    assert r['issue'] == f'https://github.com/prabhatg/no-time-physics/issues/{issue}'
    assert r['archive'] == str(original) and r['clean_replay'] == str(folder / 'replay.log')
    assert sha256(original.read_bytes()).hexdigest() == r['archive_sha256']
    freeze, score = r['scoped_freeze'], r['scoped_score']
    assert freeze == r['public_forecast']
    assert all(re.fullmatch('[0-9a-f]{40}', ref) for ref in (freeze, score))
    assert git('rev-parse', score + '^') == freeze
    git('merge-base', '--is-ancestor', score, 'HEAD')
    log = rows(folder / 'revisions.csv')
    assert {row['stage'] for row in log} == {'freeze', 'score'}
    manifest = (folder / 'FROZEN.sha256').read_text().splitlines()
    frozen = {line.split(maxsplit=1)[1].lstrip('*') for line in manifest}
    assert len(frozen) == len(manifest)
    assert {'forecast.csv', 'predict.py', 'protocol.md'} <= frozen
    frozen.add('FROZEN.sha256')
    for stage, ref in (('freeze', freeze), ('score', score)):
        tree = ref + ':' + str(folder)
        names = set(git('ls-tree', '--name-only', tree).splitlines())
        if stage == 'freeze':
            assert names == frozen, (names - frozen, frozen - names)
        else:
            assert frozen | {'apparatus.py','score.py'} <= names
        entries = [row for row in log if row['stage'] == stage]
        assert len(entries) == len(names) and {row['path'] for row in entries} == names
        tree_id = git('rev-parse', tree)
        date = git('log', '-1', '--format=%cI', ref)
        for row in entries:
            name = row['path']
            assert (row['public_commit'], row['study_tree'], row['committed']) == (ref, tree_id, date)
            assert sha256((folder / name).read_bytes()).hexdigest() == row['sha256'], name
            assert git('rev-parse', tree + '/' + name) == git('hash-object', str(folder / name)), name
    with ZipFile(original) as archive:
        expected = {p.name for p in folder.iterdir() if p.is_file() and not p.name.startswith('.')}
        assert sorted(archive.namelist()) == sorted(expected)
        for name in expected:
            assert archive.read(name) == (folder / name).read_bytes(), name
    print(lane, 'forecast ancestry, both public study trees and archive verified.')


def links():
    tracked = set(git('ls-files').splitlines())
    tracked.update(str(parent) for name in list(tracked) for parent in Path(name).parents)
    documents = [Path('README.md'), AGENT / 'RESUME.md', AGENT / 'checkpoints/LAW-0056/README.md',
                 Path('docs/evidence_B232-T620.md'), Path('docs/theory-B232-T620.md'),
                 Path('experiments/T619/result.md'), Path('experiments/T619/README.md'),
                 *Path('campaign/agent-a/studies/LAW-0056').glob('*.md'), AGENT/'reviews/T617-profile/README.md', AGENT/'reviews/PROBE-0031/README.md']
    for path in documents:
        doc = path.read_text()
        if path == Path('README.md'):
            doc = doc.split('## Previous release')[0].split('## Historical checkpoints')[0]
        if path == AGENT / 'RESUME.md':
            doc = doc.split('## Prior handoff')[0]
        if path.name.startswith('evidence_'):
            doc = doc.split('## Earlier record')[0]
        for ref in re.findall(r'\]\(([^ )]+)\)', doc):
            if '://' not in ref and not ref.startswith('#'):
                dest = os.path.normpath(path.parent / ref.split('#')[0])
                assert dest in tracked, (path, dest)
    print('Study, theory, evidence and handoff links resolve in the Git index.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Verification requires Python assertions.')
    history(allocation(), 'T619', 166)
    subprocess.run(['sha256sum','-c', RELEASE/'B232-T620.sha256'],check=True)
    with ZipFile(RELEASE/'B232-T620.zip') as z:
        assert len(set(z.namelist()))==len(z.namelist())==15
        for name in z.namelist():
            if name not in ('README.md','SHA256SUMS'):
                data=Path(name).read_bytes()
                if name==str(MANIFEST):
                    data=b''.join(data.splitlines(keepends=True)[:4])
                assert z.read(name)==data
    subprocess.run(["sha256sum","-c","campaign/agent-b/releases/B232.sha256"],check=True)
    links()
    verify()
