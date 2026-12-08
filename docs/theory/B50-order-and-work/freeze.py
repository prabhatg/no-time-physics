"""Compare numeric archives with earlier commits predating the held readouts."""
import argparse
import csv
import subprocess
import tempfile
import zipfile
from pathlib import Path
from predict import save

GROUPS=[(47,('T142','T143','T144','G206','G207'),'forecast.csv',('raw-outputs.csv','contact-records.csv','capture-words.csv')),
        (48,('T145','T146','G208','G209','G210'),'predictions.csv',('observations.csv','fine.csv')),
        (49,('T147','T148','T149','G211','G212'),'predictions.csv',('observations.csv','raw.csv')),
        (50,('T150','T151','G213','G214','G215'),'predictions.csv',('instrument.csv','observations.csv'))]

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
                forecasts=[pred]+(['forecast-words.csv'] if exp=='T142' else [])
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
    save(out,rows)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('repository',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();verify(a.repository,a.output)
