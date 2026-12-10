"""Verify publication through T614 and G654 from a staged or committed checkout."""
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
from verify_collection_T614 import rows, verify

RELEASE = Path('campaign/releases')
AGENT = Path('campaign/agent-a')
STUDY = AGENT / 'studies/LAW-0052'
MANIFEST = RELEASE / 'B231.csv'


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


def allocation():
    lanes = {}
    names = set()
    for number in range(218, 232):
        folder = AGENT / 'releases' if number < 221 else RELEASE
        group = rows(folder / f'B{number}.csv')
        if number == 231:
            group = group[:2]
            assert [r['canonical_id'] for r in group] == ['T613', 'T614']
        else:
            assert len(group) == 5
        if number == 230:
            assert [r['canonical_id'] for r in group] == ['G653', 'G654', 'T611', 'T610', 'T612']
        for r in group:
            lane, name = r['lane_id'], r['canonical_id']
            assert r['batch'] == f'B{number}' and lane not in lanes and name not in names
            names.add(name)
            lanes[lane] = r
    assert names == {f'T{i}' for i in range(570, 615)} | {f'G{i}' for i in range(633, 655)}
    for owner, sims, retro in [('Agent A', 33, 9), ('Agent B', 13, 12)]:
        kinds = Counter(r['kind'] for r in lanes.values() if r['owner'] == owner)
        assert kinds == {'executed simulation': sims, 'retrospective measurement comparison': retro}

    portfolio = rows(AGENT / 'releases/portfolio.csv')[:43]
    a_ids = {lane for lane, r in lanes.items() if r['owner'] == 'Agent A'}
    assert len(portfolio) == 43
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
    assert b_ids == {f'PROBE-{i:04d}' for i in range(1, 28)} - {'PROBE-0006', 'PROBE-0019'}
    proposal = rows(Path('campaign/agent-b/releases/proposals.csv'))[0]
    assert (proposal['lane_id'], proposal['owner'], proposal['status'], proposal['canonical_experiment']) == (
        'PROBE-0019', 'Agent B', 'acquisition-ready proposal', '')
    print('67 distinct T/G experiments plus two separate proposals. Agent A 43, Agent B 26.')
    return [lanes['LAW-0051'], lanes['LAW-0052']]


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
    assert {'cases.csv', 'forecast.csv', 'predict.py', 'protocol.md', 'infer.py'} <= frozen
    frozen.add('FROZEN.sha256')
    for stage, ref in (('freeze', freeze), ('score', score)):
        tree = ref + ':' + str(folder)
        names = set(git('ls-tree', '--name-only', tree).splitlines())
        if stage == 'freeze':
            assert names == frozen, (names - frozen, frozen - names)
        else:
            assert frozen | {'results.csv', 'records.csv', 'truth.csv', 'scores.csv', 'apparatus.py',
                             'score.py'} <= names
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


def collection():
    subprocess.run(['sha256sum', '-c', RELEASE / 'B231-T614.sha256'], check=True)
    paths = {'campaign/agent-a/archives/LAW-0051.zip', 'campaign/agent-a/archives/LAW-0052.zip',
             str(MANIFEST), 'docs/evidence_B231-T614.md', 'docs/theory-B231-T614.md',
             'campaign/releases/verify_collection_T614.py'}
    with ZipFile(RELEASE / 'B231-T614.zip') as archive:
        assert sorted(archive.namelist()) == sorted(paths | {'README.md', 'SHA256SUMS'})
        sums = ''.join(f'{sha256(archive.read(name)).hexdigest()}  {name}\n'
                       for name in sorted(paths | {'README.md'}))
        assert archive.read('SHA256SUMS') == sums.encode()
        for name in paths:
            data = Path(name).read_bytes()
            if name == str(MANIFEST):
                with MANIFEST.open(newline='') as stream:
                    reader = csv.DictReader(stream)
                    next(reader)
                    next(reader)
                    data = b''.join(data.splitlines(True)[:reader.line_num])
            assert archive.read(name) == data, name


def links():
    tracked = set(git('ls-files').splitlines())
    tracked.update(str(parent) for name in list(tracked) for parent in Path(name).parents)
    documents = [Path('README.md'), AGENT / 'RESUME.md', AGENT / 'checkpoints/LAW-0052/README.md',
                 Path('docs/evidence_B231-T614.md'), Path('docs/theory-B231-T614.md'),
                 Path('experiments/T614/result.md'), Path('experiments/T614/README.md'),
                 *STUDY.glob('*.md')]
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
    for row, tag, issue in zip(allocation(), ('T613', 'T614'), (151, 154), strict=True):
        history(row, tag, issue)
    collection()
    links()
    verify()
