"""Check B158–B177 histories from a Git checkout with experiments/ID/history.bundle,
or from the six author directories containing scoped Git repositories. Emit JSONL."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import subprocess
import tempfile

def git(d,*args):
    return subprocess.check_output(['git','-C',str(d),*args])
def show(d,commit,name):
    return git(d,'show',f'{commit}:{name}')
def paths(d,commit):
    return set(git(d,'ls-tree','-r','--name-only',commit).decode().splitlines())
def forecasts(raw,file):
    if file.endswith('.csv'):
        rows=list(csv.DictReader(io.StringIO(raw.decode())))
    else:
        data=json.loads(raw)
        rows=([dict(case=k,candidate=x[0],rival=x[1]) for k,x in data.items()]
              if isinstance(data,dict) else data)
    ans={}
    for r in rows:
        key=(str(next(r[f] for f in ['case','label','trial'] if f in r)),r.get('channel',r.get('port','')))
        assert key not in ans,key
        vals=tuple(None if r[col] in ('',None) else float(r[col]) for col in ('candidate','rival'))
        assert all(x is None or math.isfinite(x) for x in vals),key
        ans[key]=vals
    return ans
def decoded_cases(d,commit,path):
    data=json.loads(show(d,commit,path))
    return data['cases'] if isinstance(data,dict) else data
def classname(c):
    return str(next(c[n] for n in ('label','name','k','index') if n in c))
def close(x,y):
    return math.isclose(float(x),y,rel_tol=8e-9,abs_tol=1e-9)
def investigate(d,series,group,b,phase=''):
    chain=git(d,'rev-list','--reverse','HEAD').decode().splitlines()
    leaf=chain[-1]
    archive_names=paths(d,leaf)
    forecast=next(x for x in [phase+'forecasts.csv',phase+'forecast.csv',phase+'forecasts.json'] if x in archive_names)
    casefile=phase+'cases.json' if phase else {'clock':'design.json','first':'cases.json','quantum':'cases.json','nuclear':'inputs.json','thermal':'protocol.json','astro':'design.json'}[group]
    scorefile=phase+'scores.csv'
    freeze=next(c for c in chain if forecast in paths(d,c))
    scored=next(c for c in chain if scorefile in paths(d,c))
    ofs=chain.index(freeze);ofr=chain.index(scored)
    assert ofs<ofr,(series,freeze,scored)
    frozen=paths(d,freeze)
    assert casefile in frozen and phase+'protocol.md' in frozen
    assert not any(x in frozen for x in (scorefile,phase+'result.md',phase+'figure.svg')),series
    raw=show(d,freeze,forecast);f=forecasts(raw,forecast)
    cases=decoded_cases(d,freeze,casefile)
    labs=[classname(c) for c in cases]
    assert set(labs)=={k[0] for k in f},series
    assert len(f)==len(cases) or phase=='phase/',series
    if group=='first' and not phase:
        assert {(classname(c),c['port']) for c in cases}==set(f)
    for n in [forecast,casefile]:
        assert show(d,freeze,n)==show(d,leaf,n), (series,n)
    sr=list(csv.DictReader(io.StringIO(show(d,leaf,scorefile).decode())))
    emitted={}; maxerr=0.
    for r in sr:
        name=str(next(r[x] for x in ['case','label','trial'] if x in r))
        key=(name,r.get('channel','return' if group=='first' else ''))
        assert key in f,(series,key)
        for field,no in [('candidate',0),('rival',1)]:
            if f[key][no] is None:
                assert (series,name) in [('T461','zero'),('T467','empty flat')] and r[field]=='' and r['status']=='missed'
                continue
            assert close(r[field],f[key][no]),(series,key,field,r[field],f[key][no])
            maxerr=max(maxerr,abs(float(r[field])-f[key][no]))
        emitted[key]=1
    if group=='first':
        assert set(emitted)=={key for key in f if key[1]=='return'}
        ir=list(csv.DictReader(io.StringIO(show(d,leaf,'issued.csv').decode())))
        assert {(r['case'],r['port']) for r in ir}==set(f)
    else: assert set(emitted)==set(f),(series,set(f)-set(emitted))
    changes=git(d,'diff','--name-only',freeze,leaf,'--',*sorted(frozen)).decode().splitlines()
    h=hashlib.sha256
    if group=='clock': controls=[classname(c) for c in cases if c.get('role')=='calibration']
    elif group=='first':controls=sorted({s for s in labs if s.endswith('-cal')})
    elif group=='nuclear':controls=['0']
    elif group=='thermal':controls=[classname(c) for c in cases if c.get('control') or phase and c['name']=='reference']
    elif series=='G532':controls=[]
    elif group=='astro':controls=[s for s in labs if s in ('zero','calibration','zero mass','dilute and slow','zero source','empty flat','isotropic dust')]
    else:controls=[x for x in labs if x in ['zero-gate','quiet','release','off','idle','initial','zero','reference','fixed','first-off','no-contact','vacuum-A','collapsed','one-contact','calibrated']]
    num=[v for v in f.values() if None not in v]; nums=len(f); eq=sum(abs(v[0]-v[1])<=1e-9 for v in num)
    return dict(id=series,batch=b,registration=phase or 'original',freeze=freeze,score_commit=scored,head=leaf,
                history=[dict(sha=c,subject=git(d,'show','-s','--format=%s',c).decode().strip()) for c in chain],
                cases=casefile,case_sha256=h(show(d,freeze,casefile)).hexdigest(),
                forecast=forecast,forecast_sha256=h(raw).hexdigest(),design_rows=len(cases),distinct_labels=len(set(labs)),
                forecast_rows=nums,numeric_forecast_pairs=len(num),no_trigger_rows=[k[0] for k,v in f.items() if None in v],score_rows=len(sr),maximum_numeric_formatting_difference=maxerr,
                forecasts_with_equal_candidate_and_rival_at_1e_9=eq,identified_control_or_reference_labels=controls,
                changed_preexisting_paths=changes,
                preserved_forecast_and_case_bytes=True,
                source_type='retrospective_published_fit' if series=='G532' else 'synthetic_model')
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('root',type=Path);args=ap.parse_args()
    source=args.root.resolve();t,g=420,483
    groups=['clock']*4+['first']*3+['quantum']*3+['nuclear']*3+['thermal']*3+['astro']*4
    for b,group in enumerate(groups,158):
        nt=2 if b%2 else 3
        ids=[f'T{j}' for j in range(t,t+nt)]+[f'G{j}' for j in range(g,g+5-nt)]
        t+=nt;g+=5-nt
        for sid in ids:
            with tempfile.TemporaryDirectory() as tmp:
                d=source/group/sid
                if not (d/'.git').exists():
                    bundle=source/'experiments'/sid/'history.bundle'
                    if not bundle.exists():bundle=source/sid/'history.bundle'
                    if not bundle.exists():bundle=source/f'B{b}'/'files'/'experiments'/sid/'history.bundle'
                    d=Path(tmp)/sid
                    subprocess.run(['git','clone','-q',str(bundle),str(d)],check=True)
                for phase in (['','phase/'] if sid=='T459' else ['']):
                    v=investigate(d,sid,group,b,phase)
                    print(json.dumps(v,sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()
