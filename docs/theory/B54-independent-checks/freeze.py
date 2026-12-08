"""Compare numeric archives with earlier commits predating the held readouts."""
import argparse
import csv
import subprocess
import tempfile
import zipfile
from pathlib import Path
from independent import write

GROUPS=[(51,('T152','T153','T154','G216','G217'),'predictions.csv',('instrument.csv','branches.csv','detector.csv')),
        (52,('T155','T156','G218','G219','G220'),'predictions.csv',('observations.csv','fine.csv.gz','checks.csv')),
        (53,('T157','T158','T159','G221','G222'),'forecast.csv',('raw.csv','causal-traces.csv','thermal-events.csv')),
        (54,('T160','T161','G223','G224','G225'),'predictions.csv',('observations.csv','raw.csv'))]

def git(loc,*cmd):
    return subprocess.check_output(['git','-C',str(loc),*cmd],stderr=subprocess.STDOUT)
def verify(repo,out):
    rows=[]
    for n,ids,pred,markers in GROUPS:
        for exp in ids:
            with zipfile.ZipFile(repo/'project'/f'{exp}_experiment.zip') as z,tempfile.TemporaryDirectory() as t:
                tmp=Path(t);bundle=tmp/'experiment.bundle';clone=tmp/'experiment'
                bundle.write_bytes(z.read('history.bundle'))
                subprocess.run(['git','clone','-q',str(bundle),str(clone)],check=True)
                hist=git(clone,'rev-list','--first-parent','--reverse','HEAD').decode().splitlines()
                forecasts=[pred]+(['sensitivity.csv'] if n in (51,52) else ['reset-forecast.csv'] if n==53 else [])
                first_forecast=None;first_held=None
                for i,rev in enumerate(hist):
                    paths=set(git(clone,'ls-tree','-r','--name-only',rev).decode().splitlines())
                    if first_forecast is None and set(forecasts)<=paths:first_forecast=i
                    if first_held is None and paths.intersection(markers):first_held=i
                assert first_forecast is not None and first_held is not None and first_forecast<first_held,exp
                for f in forecasts:assert git(clone,'show',hist[first_forecast]+':'+f)==z.read(f),(exp,f)
                for f in set(markers).intersection(z.namelist()):
                    assert git(clone,'show','HEAD:'+f)==z.read(f),(exp,f)
                rows.append(dict(experiment=exp,batch=n,frozen_forecast_commit=hist[first_forecast],
                                 first_held_commit=hist[first_held],result_head=hist[-1],identical_forecasts=len(forecasts)))
    write(out,rows)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('repository',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();verify(a.repository,a.output)
