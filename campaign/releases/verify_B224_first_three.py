"""Audit the actual remote tree and three canonical originals without modifying a checkout."""
import csv,hashlib,io,json,pathlib,posixpath,re,subprocess,sys,zipfile
repo,sha,base=sys.argv[1:4]
def git(*args): return subprocess.check_output(['git','-C',repo,*args])
def read(p): return git('show',f'{sha}:{p}')
def check(ok,msg):
    if not ok: raise ValueError(msg)
paths=set(git('ls-tree','-r','--name-only',sha).decode().splitlines())
def rows(p):return list(csv.DictReader(io.StringIO(read(p).decode())))
register=rows('campaign/agent-a/releases/portfolio.csv')
check([x['lane_id'] for x in register]==[f'LAW-{i:04d}' for i in range(1,28)],'portfolio gap/order')
proposals=rows('campaign/agent-a/releases/proposals.csv')
check([x['lane_id'] for x in proposals]==['LAW-0014'],'separate proposals')
manifest=rows('campaign/releases/B224.csv')
check([(x['canonical_id'],x['lane_id']) for x in manifest]==[('T587','PROBE-0008'),('T588','LAW-0026'),('T589','LAW-0027')],'canonical mapping')
for x in register: check(x['original_archive'] in paths,'missing portfolio original '+x['lane_id'])
counts={}
for x in register:
    k=x['evidence_kind']
    counts[k]=counts.get(k,0)+1
archives={}
for x in manifest:
    p=x['archive'];d=read(p)
    check(hashlib.sha256(d).hexdigest()==x['archive_sha256'],p)
    with zipfile.ZipFile(io.BytesIO(d)) as z:
        check(z.testzip() is None,p+' CRC')
        archives[x['canonical_id']]={'sha256':x['archive_sha256'],'entries':len(z.infolist()),'bytes':len(d)}
    check(x['clean_replay'] in paths,x['canonical_id']+' replay')
for l in ('0026','0027'):
    target=next(x for x in register if x['lane_id']=='LAW-'+l);m=next(x for x in manifest if x['lane_id']==target['lane_id'])
    check(target['archive_sha256']==m['archive_sha256'] and target['canonical_experiment']==m['canonical_id'],'mapping')
check(git('rev-parse',f'{sha}:campaign/agent-b')==git('rev-parse',f'{base}:campaign/agent-b'),'Agent B subtree changed')
changed=git('diff','--name-only',base,sha).decode().splitlines()
check(all(not f.startswith(('manuscript','project/manuscript')) and 'manuscript' not in pathlib.Path(f).name.lower() for f in changed),'manuscript change')
pages=[f for f in changed if f.endswith('.md') and ('/studies/' not in f and '/checkpoints/' not in f and '/peer/' not in f)]
n=0
bad=[]
for p in pages:
    for link in re.findall(r'\]\(([^)\s]+)\)',read(p).decode()):
        if '://' in link or link.startswith(('#','mailto:')):continue
        q=posixpath.normpath(posixpath.join(posixpath.dirname(p), link.split('#')[0]))
        if q not in paths and not any(s.startswith(q.rstrip('/')+'/') for s in paths): bad.append(p+' -> '+q)
        n+=1
check(not bad,str(bad))
print(json.dumps(dict(commit=sha,base=base,changed=len(changed),verified_index_links=n,portfolio_counts=counts,archives=archives),indent=2))
