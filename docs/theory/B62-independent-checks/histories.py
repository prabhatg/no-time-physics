"""Verify forecast ancestry, solver/protocol freeze, archived data and cross-batch source bytes."""
import argparse,hashlib,subprocess,tempfile,zipfile
from pathlib import Path
from counts import GROUPS
from residence import write

FORECAST=[('predictions.csv','forecast-crossings.csv','forecast-terminal.csv','forecast-launches.csv','forecast-flow.csv','forecast-piston.csv'),
          ('predictions.csv','short-predictions.csv','sensitivity.csv'),('forecast.csv','bath-forecast.csv'),('predictions.csv',)]
HELD=[('instrument.csv','crossings.csv','launches.csv','piston-records.csv','outcome-readings.csv'),
      ('observations.csv','short-held.csv','fine.csv.gz','visits.csv.gz'),('raw.csv','reunions.csv.gz','pickup.csv.gz','blind-pickup.csv.gz'),
      ('observations.csv','raw.csv')]
def git(d,*cmd):
    return subprocess.check_output(['git','-C',str(d),*cmd],stderr=subprocess.PIPE)
def check(repo,out):
    rows=[];source=[];ex=repo/'experiments'
    for j,group in enumerate(GROUPS):
        for e in group:
            d=ex/e
            with tempfile.TemporaryDirectory() as td,zipfile.ZipFile(repo/'project'/f'{e}_experiment.zip') as z:
                tmp=Path(td);bundle=tmp/'exp.bundle';c=tmp/'checkout';bundle.write_bytes(z.read('history.bundle'))
                subprocess.run(['git','clone','-q',str(bundle),str(c)],check=True)
                hist=git(c,'rev-list','--reverse','--first-parent','HEAD').decode().splitlines()
                trees=[set(git(c,'ls-tree','-r','--name-only',v).decode().splitlines()) for v in hist]
                f=next(i for i,k in enumerate(trees) if set(FORECAST[j])<=k);held=next(i for i,k in enumerate(trees) if set(HELD[j])&k)
                assert f<held
                programs={k for k in trees[f] if k.endswith(('.py','.smt2')) or k=='protocol.md'}
                for k in programs:assert git(c,'show',hist[f]+':'+k)==git(c,'show',hist[-1]+':'+k),(e,k)
                altered={k for k in (trees[0]&programs) if git(c,'show',hist[0]+':'+k)!=git(c,'show',hist[f]+':'+k)}
                for k in HELD[j]:assert git(c,'show','HEAD:'+k)==z.read(k)==(d/k).read_bytes(),(e,k)
                for k in FORECAST[j]:
                    payload=git(c,'show',hist[f]+':'+k);assert payload==z.read(k)==(d/k).read_bytes()
                    rows.append(dict(experiment=e,table=k,sha256=hashlib.sha256(payload).hexdigest(),registered=hist[0],
                                frozen=hist[f],first_held=hist[held],result=hist[-1],solver_protocol_files=len(programs),
                                changed_before_forecast='|'.join(sorted(altered))))
            if j==0:pairs=[('g227-source.json','G227','source-tomography.json'),('g231-short.json','G231','short-records.json')]
            elif j==1:pairs=[(k,'G228',k) for k in ('loop-counts.csv','quadratures.csv','calibration.csv','wrap-counts.csv')]
            elif j==2:pairs=[('piston-short.json','G237','piston-short.json')]
            else:pairs=[('B58-source.json','T170','calibration.json')]
            for local,old,oldfile in pairs:
                b=(d/local).read_bytes();prior=ex/old/oldfile
                original=prior.read_bytes() if prior.is_file() else git(repo,'show',f'HEAD:experiments/{old}/{oldfile}')
                assert b==original,(e,local)
                source.append(dict(experiment=e,local_file=local,predecessor=old,predecessor_file=oldfile,sha256=hashlib.sha256(b).hexdigest()))
    write(out/'forecast-history.csv',rows);write(out/'source-history.csv',source)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('repository',type=Path);p.add_argument('output',type=Path);a=p.parse_args();check(a.repository,a.output)
