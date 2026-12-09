"""Verify a GitHub revision in a fresh sparse checkout and replay study ZIP contents."""
import argparse,csv,hashlib,json,os
from pathlib import Path
import re,subprocess,tempfile,zipfile

p=argparse.ArgumentParser()
p.add_argument('sha');p.add_argument('batch');p.add_argument('checkout')
a=p.parse_args()
repo='https://github.com/prabhatg/no-time-physics.git'
d=Path(a.checkout).resolve(); d.mkdir(parents=True,exist_ok=False)
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['MPLBACKEND']='Agg';os.environ['PYTHONDONTWRITEBYTECODE']='1'
def cmd(args,cwd,quiet=False):
    r=subprocess.run(args,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if r.returncode: raise RuntimeError(str(args)+' '+r.stdout[-2800:])
    return r.stdout.strip()
def git(*args):return cmd(['git',*args],d)
def dig(p):return hashlib.sha256(p.read_bytes()).hexdigest()
git('init','-q');git('remote','add','origin',repo);git('config','remote.origin.promisor','true');git('config','remote.origin.partialclonefilter','blob:none')
git('fetch','--depth=1','--filter=blob:none','origin',a.sha)
git('sparse-checkout','init','--no-cone')
frozen_manifest=list(csv.DictReader(git('show',f'FETCH_HEAD:campaign/agent-a/releases/{a.batch}.csv').splitlines()))
git('sparse-checkout','set','--no-cone','/campaign/agent-a/','/docs/evidence.md',f'/docs/evidence_{a.batch}.md',f'/docs/{a.batch}.md',f'/docs/theory-after-{a.batch}.md',*[f'/experiments/{row["canonical_id"]}/' for row in frozen_manifest])
git('checkout','--detach','FETCH_HEAD')
assert git('rev-parse','HEAD')==a.sha
camp=d/'campaign/agent-a';rel=camp/'releases'
manifest=list(csv.DictReader((rel/(a.batch+'.csv')).open()))
assert len(manifest)==5
# Check links against the complete Git tree, including targets omitted by sparse checkout.
tree=set(git('ls-tree','-r','--name-only','HEAD').splitlines())
def validate_links(path):
    for value in re.findall(r'\]\(([^ )]+)\)', path.read_text()):
        if value.startswith(('http://','https://','#','mailto:')): continue
        target=value.split('#',1)[0]
        rel=(path.parent/target).resolve().relative_to(d).as_posix()
        if rel not in tree and not any(k.startswith(rel.rstrip('/')+'/') for k in tree):
            raise ValueError(f'{path.relative_to(d)} -> {value}')
for path in [d/'docs/evidence.md',d/'docs'/(a.batch+'.md'),d/'docs'/('theory-after-'+a.batch+'.md')]: validate_links(path)
cmd(['sha256sum','-c',str(rel/(a.batch+'.sha256'))],d)
collection=rel/(a.batch+'.zip')
results=[]
with zipfile.ZipFile(collection) as batchzip:
    assert batchzip.testzip() is None
    for row in manifest:
        lane=row['lane_id'];real=camp/'studies'/lane;arc=d/row['archive']
        assert dig(arc)==row['archive_sha256']
        assert batchzip.read(row['archive'])==arc.read_bytes()
        validate_links(d/'experiments'/row['canonical_id']/'result.md')
        validate_links(real/'result.md')
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(arc) as z:
                assert all(f.startswith(lane+'/') and '..' not in Path(f).parts for f in z.namelist());z.extractall(tmp)
            s=Path(tmp)/lane
            for f in s.rglob('*.sh'):f.chmod(0o755)
            cmd(['sha256sum','-c','SHA256SUMS'],s)
            for f in s.rglob('*'):
                if f.is_file():assert (real/f.relative_to(s)).read_bytes()==f.read_bytes(),str(f)
            clone=Path(tmp)/'history'
            cmd(['git','clone','-q','-b','study',str(s/'history.bundle'),str(clone)],s)
            assert cmd(['git','rev-parse','HEAD'],clone)==row['scoped_score']
            assert cmd(['git','rev-list','--max-parents=0','HEAD'],clone)==row['scoped_freeze']
            replay=(['sh','verify.sh'] if (s/'verify.sh').exists() else ['python','replay.py'] if (s/'replay.py').exists() else ['sh','replay.sh'])
            before={f.relative_to(s):dig(f) for f in s.rglob('*') if f.is_file()}
            out=cmd(replay,s)
            changed=[str(path) for path,expected in before.items() if dig(s/path)!=expected]
            if changed: raise ValueError(f'{lane} replay changed archived files: {changed}')
            results.append(dict(lane_id=lane,canonical_id=row['canonical_id'],scoped_score=row['scoped_score'],command=replay,log=out[-1800:]))
# Proposal-only records travel with the acquisition plan and receive no T/G number.
    propfile=rel/'proposals.csv'
    if propfile.exists():
        for row in csv.DictReader(propfile.open()):
            archive=row.get('package','')
            if not archive or archive not in batchzip.namelist():continue
            lane=row['lane_id']; assert not row.get('canonical_experiment')
            assert batchzip.read(archive)==(d/archive).read_bytes()
            assert dig(d/archive)==row['archive_sha256']
            with tempfile.TemporaryDirectory() as tmp,zipfile.ZipFile(d/archive) as z:
                assert all(n.startswith(lane+'/') and '..' not in Path(n).parts for n in z.namelist())
                z.extractall(tmp); plan=Path(tmp)/lane
                cmd(['sha256sum','-c','SHA256SUMS'],plan)
                cmd(['git','clone','-q','-b','study',str(plan/'history.bundle'),str(Path(tmp)/'design-history')],plan)
                native=camp/'proposals'/lane
                for f in plan.rglob('*'):
                    if f.is_file():assert (native/f.relative_to(plan)).read_bytes()==f.read_bytes()
                cmd(['sh','replay.sh'],plan)
                cmd(['sha256sum','-c','SHA256SUMS'],plan)
                results.append(dict(lane_id=lane,kind='proposal planning replay only',canonical_id=None))
print(json.dumps(dict(public_sha=a.sha,batch=a.batch,clean_checkout=True,manifest_archive_history_links='pass',replay=results),indent=2))
