#!/usr/bin/env python3
"""Verify the B178–B197 original ZIP histories and their registered numbers."""
import argparse
import ast
import csv
import hashlib
import io
import json
import math
import re
import subprocess
import tempfile
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BATCH_NAMES=list(range(178,198))
def git(repo,*args):
 return subprocess.check_output(['git','-C',str(repo),*args],stderr=subprocess.PIPE)
def text(b):return b.decode()
def table(b):return list(csv.DictReader(io.StringIO(text(b))))
def digest(b):return hashlib.sha256(b).hexdigest()
def load_case(raw):
 z=json.loads(raw);return z['cases'] if isinstance(z,dict) else z
def label(x,i):
 return str(x.get('label',x.get('name',x.get('case',i))))
def cmp(a,b):
 if a in ('',None) or b in ('',None):
  assert a in ('',None) and b in ('',None),(a,b)
  return 0.,0.
 x=float(a);y=float(b)
 assert math.isfinite(x) and math.isfinite(y),(x,y)
 err=abs(x-y);scaled=err/max(1.,abs(x),abs(y))
 assert scaled<1e-10,(a,b,err,scaled)
 return err,scaled

def forecasts(files,ff,scores,scope=''):
 name=scope+ff;sc=table(files[scope+scores]); vals={}
 if ff.endswith('.csv'):
  for r in table(files[name]):vals[(str(r['case']),r.get('metric',''))]=(r['candidate'],r['rival'])
 else:
  z=json.loads(files[name])
  if isinstance(z,list):
   vals={(str(r['case']),''):(r['candidate'],r['rival']) for r in z}
  else:
   for case,p in z.items():
    a,b=(p['candidate'],p['rival']) if isinstance(p,dict) else p
    if isinstance(a,list):
     # Read the author's frozen observable order, independently of CSV row ordering.
     tree=ast.parse(text(files['apparatus.py']))
     labels=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='LABEL' for t in n.targets))
     assert len(a)==len(b)==len(labels)
     vals.update({(case,j):(c,d) for j,c,d in zip(labels,a,b)})
    else:vals[(case,'')]=(a,b)
 seen=set();errs=[];numeric=0
 for r in sc:
  k=(str(r.get('case',r.get('label'))),r.get('channel',r.get('metric','')));a,b=vals[k];assert k not in seen;seen.add(k)
  if a not in ('',None) and b not in ('',None):numeric+=1
  if scores=='scores.csv':
   errs.extend([cmp(a,r['candidate']),cmp(b,r['rival'])])
  else:
   # G570's closure reads only the observed quantity; compare the two frozen
   # forecasts independently, and preserve their lack of a score-table echo.
   assert math.isfinite(float(r['observed']))
 assert seen==set(vals)
 return dict(pairs=len(vals),numeric=numeric,slots=len({x for x,y in vals}),labels=sorted({x for x,y in vals}),score_table=scope+scores,
             max_echo_error=max((x for x,y in errs),default=None),max_relative=max((y for x,y in errs),default=None))
def ledger(b,files):
 score=table(files['scores.csv'])
 if b==178:
  c=Counter();recs=json.loads(files['records.json'])
  for rec in recs.values():
   for key in ['X','Y']:
    r=rec[key]
    assert r['returned']==r['plus']+r['minus']
    assert r['issued']==r['returned']+r['exhausted']+r['no_exchange_by_gate']+r['return_lost']
    c.update({'phase_'+k:r[k] for k in ['issued','returned','plus','minus','exhausted','return_lost','no_exchange_by_gate']})
   for key in ['A','B']:
    r=rec[key];assert r['received']+r['missed']==r['emitted']
    assert r['issued']==r['exhausted']+r['emitted']+r['no_emission']
    c.update({'pulse_'+k:r[k] for k in ['issued','emitted','received','exhausted','missed','no_emission']})
   c['paired_mark_repeats']+=rec['survey']['paired_repeats']
  c['configurations']=len(recs);return 'clock-vector',c
 if b in (179,180,181):
  recs=json.loads(files['records.json']);cs=Counter()
  for r in recs.values():
   keys=('issued','returned','exhausted','no_trigger_or_missed_gate','missed_relay')
   v={k:r[k] for k in keys};assert v['issued']==sum(v[k] for k in keys[1:]);cs.update(v)
   if 'plus' in r:assert r['returned']==r['plus']+r['minus']
  cs['configurations']=len(recs);cs['unread_configurations']=sum(not r.get('observed') for r in score);return 'clock-trials',cs
 if 182<=b<=187 or 194<=b<=197:
  ss=Counter(r['status'] for r in score);rr=sum(v for k,v in ss.items() if k=='returned');ex=sum(v for k,v in ss.items() if 'exhaust' in k);miss=sum(v for k,v in ss.items() if 'miss' in k)
  assert rr+ex+miss==len(score),(ss,score[0])
  c=Counter(dict(configurations=len(score),returned=rr,exhausted=ex,missed=miss))
  if 182<=b<=184:
   c.update({'role_'+role:n for role,n in Counter(r['role'] for r in score).items()})
  return 'configurations',c
 if 188<=b<=190:
  c=Counter()
  for r in table(files['trial-ledger.csv']):
   v={k:int(r[k]) for k in ['issued','returned','missed_return','exhausted','positive','negative_accepted','vetoed']}
   assert v['issued']==v['returned']+v['missed_return']+v['exhausted']
   assert v['returned']==v['positive']+v['negative_accepted']+v['vetoed']
   c.update(v);c['profiles']+=1
  c['configurations']=len(score);return 'detector-shots',c
 if 191<=b<=193:
  c=Counter()
  for r in table(files['readings.csv']):
   mass={k:float(r[k]) for k in ['returned','missed','exhausted']};assert abs(sum(mass.values())-1)<1e-9,mass;c.update(mass)
  c['configurations']=len(score);return 'probability-mass',c
 raise ValueError(b)
def sha_file(root,b,case):
 name=f'{case}_experiment.zip'
 d=root/f'B{b}'/'files' if (root/f'B{b}'/'files').is_dir() else root
 cp=d/'docs'/f'B{b}_checksums.sha256'
 lines=[s.split() for s in cp.read_text().splitlines()]
 sha=next(h for h,path in lines if Path(path).name==name)
 return d/'project'/name,sha
def audit(job):
 root,b,sid=job
 p,expected=sha_file(root,b,sid);raw=p.read_bytes();assert digest(raw)==expected
 with zipfile.ZipFile(io.BytesIO(raw)) as z:files={f:z.read(f) for f in z.namelist() if not f.endswith('/')}
 hashes={s.split('  ',1)[1]:s.split('  ',1)[0] for s in text(files['SHA256SUMS']).splitlines()};assert set(hashes)==set(files)-{'SHA256SUMS'}
 for k,v in hashes.items():assert digest(files[k])==v,(sid,k)
 with tempfile.TemporaryDirectory() as tmp:
  d=Path(tmp);bundle=d/'history.bundle';bundle.write_bytes(files['history.bundle'])
  repo=d/'scope';subprocess.run(['git','clone','-q',str(bundle),str(repo)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
  ar=json.loads(files['archive-history.json']);head=text(git(repo,'rev-parse','HEAD')).strip();assert head==ar['head']
  history=text(git(repo,'rev-list','--reverse','HEAD')).splitlines();assert len(history)==ar['commits'];freeze=history[0];assert ar['freeze'] in history
  tracked=text(git(repo,'ls-files')).splitlines();assert set(tracked)==set(files)-{'SHA256SUMS','archive-history.json','history.bundle'}
  for f in tracked:assert (repo/f).read_bytes()==files[f],(sid,f)
  firstpaths=set(text(git(repo,'ls-tree','-r','--name-only',freeze)).splitlines())
  ff=next(k for k in ('forecast.csv','forecasts.csv','forecasts.json') if k in firstpaths)
  casefile=next(k for k in ('cases.json','inputs.json','protocol.json','design.json') if k in firstpaths and isinstance(load_case(files[k]),list))
  assert 'protocol.md' in firstpaths and 'scores.csv' not in firstpaths
  for k in (ff,casefile,'protocol.md'):assert git(repo,'show',freeze+':'+k)==files[k],(sid,k)
  scorecommit=text(git(repo,'log','--reverse','--format=%H','--diff-filter=A','--','scores.csv')).splitlines()[0]
  assert history.index(scorecommit)>0
  git(repo,'merge-base','--is-ancestor',freeze,scorecommit)
  assert git(repo,'show',scorecommit+':scores.csv')==files['scores.csv'],(sid,'primary scores changed')
  # A no-change log also guards against an intermediate edit followed by restoration.
  assert not git(repo,'log','--format=%H',freeze+'..HEAD','--',ff,casefile,'protocol.md').strip()
  assert not git(repo,'log','--format=%H',scorecommit+'..HEAD','--','scores.csv').strip()
  primary=forecasts(files,ff,'scores.csv')
  cases=load_case(files[casefile]);labels=[label(r,i) for i,r in enumerate(cases)]
  assert sorted(labels)==primary['labels'],(sid,labels,primary['labels'])
  protected={k for k in firstpaths if k.endswith(('.json','.csv','.tsv','.md','.smt2','.lean'))}
  changed=[k for k in sorted(firstpaths) if files.get(k)!=git(repo,'show',freeze+':'+k)]
  extra=[]
  for pref in sorted({p.rsplit('/',1)[0]+'/' for p in tracked if p.endswith('/forecast.csv')}):
   fk=pref+'forecast.csv';sk=pref+'readings.csv'
   if sk not in tracked:continue
   later=text(git(repo,'log','--reverse','--format=%H','--diff-filter=A','--',fk)).splitlines()[0]
   later_score=text(git(repo,'log','--reverse','--format=%H','--diff-filter=A','--',sk)).splitlines()[0]
   assert history.index(later_score)>history.index(later)>history.index(scorecommit)
   git(repo,'merge-base','--is-ancestor',later,later_score)
   for k in (fk,pref+'cases.json',pref+'protocol.md'):assert git(repo,'show',later+':'+k)==files[k]
   assert git(repo,'show',later_score+':'+sk)==files[sk]
   e=forecasts(files,'forecast.csv','readings.csv',pref);e.update(freeze=later,score_commit=later_score)
   extra.append(e)
  g,counts=ledger(b,files)
  others=[]
  for c in history[1:]:
   pp=text(git(repo,'show','--format=%s','--name-only',c)).splitlines()
   others.append(dict(commit=c,subject=pp[0],paths=[k for k in pp[1:] if k]))
  rrows=table(files['scores.csv'])
  vector=[float(x) if x not in ('',None) else None for row in rrows for x in [row.get('observed',row.get('measured'))]]
  nullrows=sum(x is None for x in vector)
  physical=[{k:v for k,v in c.items() if k not in ('name','label','role','seed','label_seed','control')} for c in cases]
  sig=lambda z:digest(json.dumps(z,sort_keys=True,separators=(',',':')).encode())
  clos=None
  if extra:
   extra_rows=table(files['closure/readings.csv']);xf=table(files['closure/forecast.csv'])
   mass=defaultdict(set)
   for r,s in zip(extra_rows,xf,strict=True):
    assert (r['case'],r['metric'])==(s['case'],s['metric'])
    weights=tuple(float(r[k]) for k in ('returned','missed','exhausted'))
    assert abs(sum(weights)-1)<1e-9 and all(abs(float(r[k])-float(s[k]))<1e-8 for k in ('returned','missed','exhausted'))
    mass[r['case']].add(weights)
   assert all(len(v)==1 for v in mass.values())
   clos={k:list(next(iter(v))) for k,v in mass.items()}
  return dict(id=sid,batch=b,physical_input_fingerprints=list(map(sig,physical)),full_observed_vector_fingerprint=sig([round(v,8) if v is not None else None for v in vector]), unavailable_primary_rows=nullrows, supplemental_cohort_weights=clos,archive_sha256=expected,history_bundle_sha256=digest(files['history.bundle']),head=head,freeze=freeze,archive_freeze=ar['freeze'],
     primary_score_commit=scorecommit,commits=len(history),scored_table_unchanged=True,frozen_cases=casefile,frozen_forecasts=ff,
     changed_frozen_files=changed,changed_registered_documents=sorted(set(changed)&protected),primary=primary,additional=extra,
     ledger_type=g,counts=dict(counts),history=others)
def jobs(source,partial):
 t,g=470,533
 for b in BATCH_NAMES:
  nt=3 if b%2==0 else 2
  ids=[f'T{k}' for k in range(t,t+nt)]+[f'G{k}' for k in range(g,g+5-nt)]
  t+=nt;g+=5-nt
  if partial and not (source/f'B{b}'/'prepared').is_file():continue
  for i in ids:yield source,b,i
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path,help='Full repository checkout or directory holding B178/files, …, B197/files');p.add_argument('--output',required=True,type=Path);p.add_argument('--allow-partial',action='store_true')
 a=p.parse_args()
 with ThreadPoolExecutor(max_workers=5) as workers: records=list(workers.map(audit,jobs(a.source,a.allow_partial)))
 if not a.allow_partial:assert len(records)==100
 a.output.parent.mkdir(exist_ok=True,parents=True);a.output.write_text(''.join(json.dumps(record,sort_keys=True)+'\n' for record in records))
 print(f'{len(records)} archived studies verified, {sum(x["primary"]["slots"] for x in records)} original settings')
if __name__=='__main__':main()
