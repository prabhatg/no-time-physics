"""Cross-lane publication checks through T612 and G654. Run from the repository root."""
from pathlib import Path
import csv, hashlib, sys, subprocess, zipfile, re, os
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
for i in range(218,231):
    root=Path('campaign/agent-a/releases' if i<221 else 'campaign/releases')
    rows=read(root/f'B{i}.csv')
    if i<230: assert len(rows)==5
    if i==230:
        assert len(rows)==5
        assert [r['canonical_id'] for r in rows]==['G653','G654','T611','T610','T612']
    if i==229: assert [x['canonical_id'] for x in rows]==['T606','T607','T608','G652','T609']
    for x in rows:
        a=x['lane_id']
        name=x['canonical_id']
        assert name not in names and a not in lanes
        assert x['batch']==f'B{i}'
        names.add(name)
        lanes[a]=x
assert names=={f'T{i}' for i in range(570,613)}|{f'G{i}' for i in range(633,655)}
for owner,n in [('Agent A',40),('Agent B',25)]:
    ids={k for k,v in lanes.items() if v['owner']==owner}
    assert len(ids)==n
    if owner=='Agent A':
        portfolio=read('campaign/agent-a/releases/portfolio.csv')
        assert ids|{'LAW-0014'}=={x['lane_id'] for x in portfolio[:41]}
    print(owner,n,'executed or retrospective plus one proposal')
assert len(portfolio[:41])==41
assert Counter(row['evidence_kind'] for row in portfolio[:41])=={'executed simulation':31,'retrospective measurement comparison':9,'acquisition-ready proposal':1}
for row in rows:
    assert sha(row['archive'])==row['archive_sha256']
for a in ['LAW-0047','LAW-0048','LAW-0049','LAW-0050']:
    row=lanes[a]
    d=Path(row['clean_replay']).parent
    frozen,score=row['scoped_freeze'],row['scoped_score']
    assert sha(row['archive'])==row['archive_sha256']
    assert git('rev-parse',score+'^')==frozen
    assert set(git('ls-tree','--name-only',frozen+':'+str(d)).splitlines())=={'cases.csv','FROZEN.sha256','forecast.csv','predict.py','protocol.md'} | ({'port_forecast.csv'} if a=='LAW-0049' else {'infer.py','catalog.csv','design.csv'} if a=='LAW-0050' else set())
    for ref in [frozen,score]:
        for f in git('ls-tree','--name-only',ref+':'+str(d)).splitlines():
            assert git('rev-parse',ref+':'+str(d/f))==git('hash-object',str(d/f))
    with zipfile.ZipFile(row['archive']) as z:
        assert set(z.namelist())=={p.name for p in d.iterdir() if p.is_file() and not p.name.startswith('.')}
        for name in z.namelist():
            assert z.read(name)==(d/name).read_bytes()
        assert len(z.namelist())==len(set(z.namelist()))
sys.dont_write_bytecode=True
from verify_collection_T612 import verify
verify()
subprocess.run(['sha256sum','-c','campaign/releases/B230-complete.sha256'],check=True)
with zipfile.ZipFile('campaign/releases/B230-complete.zip') as z:
    for obj in z.namelist():
        if obj in ['README.md','SHA256SUMS']: continue
        target=Path(obj).read_bytes()
        if obj=='campaign/releases/B230.csv':
            target=b''.join(target.splitlines(keepends=True)[:6])
        assert z.read(obj)==target,obj
assert Path('docs/evidence_B230-T612.md').read_text().startswith('# Evidence through T612 and G654')
tracked=set(git('ls-tree','-r','--name-only','HEAD').splitlines())|set(git('ls-files').splitlines())
subprocess.run([sys.executable,'campaign/agent-a/peer/PROBE-0027/opening/verify.py'],check=True)
for name in ['README.md','campaign/agent-a/peer/PROBE-0027/audit/README.md',
             'campaign/agent-a/studies/LAW-0050/FORMAL.md',
             'campaign/agent-a/studies/LAW-0050/HISTORY.md',
             'campaign/agent-a/peer/T611-transmission/README.md','campaign/agent-a/peer/PROBE-0027/README.md',
             'campaign/agent-a/peer/PROBE-0027/opening/README.md',
             'campaign/agent-a/studies/LAW-0049/FORMAL.md',
             'campaign/agent-a/studies/LAW-0049/HISTORY.md',
             'campaign/agent-a/peer/T611-choice/README.md','campaign/agent-a/studies/LAW-0048/FORMAL.md',
             'campaign/agent-a/studies/LAW-0048/HISTORY.md',
             'campaign/agent-a/peer/G654-composition/README.md',
             'campaign/agent-a/peer/G654-composition/MEDIUM.md',
             'campaign/agent-a/peer/G653-medium/README.md','docs/evidence_B230-T612.md','docs/theory-B230-T612.md','campaign/agent-a/RESUME.md','campaign/agent-a/checkpoints/LAW-0050/README.md']+[f'campaign/agent-a/studies/LAW-00{i}/README.md' for i in (47,48,49,50)]+[f'experiments/{code}/{name}.md' for code in ('G653','G654','T611','T612') for name in ('result','README')]:
    p=Path(name)
    doc=p.read_text()
    if name=='README.md':doc=doc.split('## Historical checkpoints')[0]
    if name=='campaign/agent-a/RESUME.md':doc=doc.split('## Prior handoff')[0]
    if name.startswith('docs/evidence_'):doc=doc.split('## Earlier record')[0]
    for ref in re.findall(r'\]\(([^ )]+)\)',doc):
        if '://' not in ref and not ref.startswith('#'):
            obj=os.path.normpath(p.parent/ref.split('#')[0])
            assert obj in tracked,(name,obj)
print('65 unique experimental IDs, correct mapping, scoped freeze ancestry, byte checks and new links passed.')
