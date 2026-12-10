"""Cross-lane publication checks through T609. Run from the repository root."""
from pathlib import Path
import csv, hashlib, sys, subprocess, tempfile, zipfile, re, os
from collections import Counter

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def read(p):
    with open(p) as f:
        return list(csv.DictReader(f))

def git(*args):
    return subprocess.check_output(['git',*args],text=True).strip()

lanes={}
names=set()
for i in range(218,230):
    root=Path('campaign/agent-a/releases' if i<221 else 'campaign/releases')
    rows=read(root/f'B{i}.csv')
    if i<229: assert len(rows)==5
    else: assert [x['canonical_id'] for x in rows]==['T606','T607','T608','G652','T609']
    for x in rows:
        a=x['lane_id']
        name=x['canonical_id']
        assert name not in names and a not in lanes
        assert x['batch']==f'B{i}'
        names.add(name)
        lanes[a]=x
assert names=={f'T{i}' for i in range(570,610)}|{f'G{i}' for i in range(633,653)}
for owner,n in [('Agent A',36),('Agent B',24)]:
    ids={k for k,v in lanes.items() if v['owner']==owner}
    assert len(ids)==n
    if owner=='Agent A':
        portfolio=read('campaign/agent-a/releases/portfolio.csv')
        assert ids|{'LAW-0014'}=={x['lane_id'] for x in portfolio[:37]}
    print(owner,n,'executed or retrospective plus one proposal')
assert len(portfolio[:37])==37
assert Counter(row['evidence_kind'] for row in portfolio[:37])=={'executed simulation':27,'retrospective measurement comparison':9,'acquisition-ready proposal':1}
for row in rows:
    assert sha(row['archive'])==row['archive_sha256']
for a in ['LAW-0046']:
    row=lanes[a]
    d=Path(row['clean_replay']).parent
    frozen,score=row['scoped_freeze'],row['scoped_score']
    assert sha(row['archive'])==row['archive_sha256']
    assert git('rev-parse',score+'^')==frozen
    assert set(git('ls-tree','--name-only',frozen+':'+str(d)).splitlines())=={'FROZEN.sha256','forecast.csv','predict.py','protocol.md'}
    for ref in [frozen,score]:
        for f in git('ls-tree','--name-only',ref+':'+str(d)).splitlines():
            assert git('rev-parse',ref+':'+str(d/f))==git('hash-object',str(d/f))
    with tempfile.TemporaryDirectory() as t,zipfile.ZipFile(row['archive']) as z:
        assert set(z.namelist())=={p.name for p in d.iterdir() if p.is_file() and not p.name.startswith('.')}
        for name in z.namelist():
            assert z.read(name)==(d/name).read_bytes()
        z.extractall(t)
        log=subprocess.check_output(['sh','replay.sh'],cwd=t,text=True)
        print(log.splitlines()[-1],sha(row['archive']))
assert Path('docs/evidence_B229-T609.md').read_text().startswith('# Evidence through T609 and G652')
tracked=set(git('ls-tree','-r','--name-only','HEAD').splitlines())|set(git('ls-files').splitlines())
for name in ['README.md','campaign/agent-a/peer/PROBE-0026/README.md','docs/evidence_B229-T609.md','docs/theory-B229-T609.md','campaign/agent-a/RESUME.md','campaign/agent-a/checkpoints/LAW-0046/README.md']+[f'campaign/agent-a/studies/LAW-00{i}/README.md' for i in (46,)]+[f'experiments/{code}/{name}.md' for code in ('T609',) for name in ('result','README')]:
    p=Path(name)
    doc=p.read_text()
    if name=='README.md':doc=doc.split('## Historical checkpoints')[0]
    if name=='campaign/agent-a/RESUME.md':doc=doc.split('## Prior handoff')[0]
    if name.startswith('docs/evidence_'):doc=doc.split('## Earlier record')[0]
    for ref in re.findall(r'\]\(([^ )]+)\)',doc):
        if '://' not in ref and not ref.startswith('#'):
            obj=os.path.normpath(p.parent/ref.split('#')[0])
            assert obj in tracked,(name,obj)
print('60 unique experimental IDs, correct mapping, scoped freeze ancestry, byte checks and new links passed.')
