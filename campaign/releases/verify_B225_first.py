#!/usr/bin/env python3
"""Verify the first B225 row and the completed B224 allocation."""
import csv
import hashlib
import json
import pathlib

root=pathlib.Path(__file__).resolve().parents[2]

with (root/'campaign/releases/B224.csv').open(newline='') as f:
    b224=list(csv.DictReader(f))
assert len(b224)==5
assert [r['canonical_id'] for r in b224]==['T587','T588','T589','T590','T591']
assert len({r['lane_id'] for r in b224})==5

with (root/'campaign/releases/B225.csv').open(newline='') as f:
    b225=list(csv.DictReader(f))
assert len(b225)==1
r=b225[0]
assert (r['batch'],r['owner'],r['lane_id'],r['canonical_id'],r['kind']) == (
    'B225','Agent A','LAW-0028','T592','retrospective measurement comparison')

archive=root/r['archive']
assert hashlib.sha256(archive.read_bytes()).hexdigest()==r['archive_sha256']
score=json.loads((root/'campaign/agent-a/studies/LAW-0028/score.json').read_text())
assert score['verdict']=='PASS'
assert score['fundamental_only_rival']=='REJECTED'
assert score['two_harmonic_overlap'] is True
assert abs(score['primary_f7_minus_f5_khz']+108.9)<1e-9

with (root/'campaign/agent-a/releases/portfolio.csv').open(newline='') as f:
    portfolio=list(csv.DictReader(f))
ids=[r['lane_id'] for r in portfolio]
assert ids==[f'LAW-{i:04d}' for i in range(1,29)]
assert portfolio[-1]['canonical_experiment']=='T592' and portfolio[-1]['group']=='B225'
assert len([r for r in portfolio if r['evidence_kind']=='executed simulation'])==19
assert len([r for r in portfolio if r['evidence_kind']=='retrospective measurement comparison'])==8
assert len([r for r in portfolio if r['evidence_kind']=='acquisition-ready proposal'])==1

evidence=(root/'docs/evidence.md').read_text()
assert 'Evidence through T592' in evidence and 'B224 is complete' in evidence
assert (root/'experiments/T592/result.md').exists()
print('PASS: B224 has five unique rows; B225 opens with T592/LAW-0028; 28 LAW rows and archive digest verified')
