"""Verify numerical forecast ancestry, unchanged hashed tables and exact archive/public copies."""
import argparse
import hashlib
import subprocess
import tempfile
import zipfile
from pathlib import Path
from counts import GROUPS
from predict import write

SCOPES=[
    (('predictions.csv','precision.csv'),('instrument.csv','branches.csv','detector.csv','observations.csv')),
    (('predictions.csv','sensitivity.csv'),('observations.csv','fine.csv.gz','visits.csv.gz','scores.csv')),
    (('forecast.csv','reset-forecast.csv','profile-forecast.csv'),('raw.csv','grants.csv','reservoir.csv','source-profile.csv','scores.csv')),
    (('predictions.csv',),('observations.csv','raw.csv','scores.csv','intervals.csv'))]
def git(c,*args):
    return subprocess.check_output(['git','-C',str(c),*args],stderr=subprocess.PIPE)
def sha(x):return hashlib.sha256(x).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('repository',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    rows=[]
    for (batch,ids),(forecasts,held) in zip(enumerate(GROUPS,55),SCOPES):
        for e in ids:
            with zipfile.ZipFile(a.repository/'project'/f'{e}_experiment.zip') as z,tempfile.TemporaryDirectory() as t:
                tmp=Path(t);bundle=tmp/'history.bundle';clone=tmp/e;bundle.write_bytes(z.read('history.bundle'))
                subprocess.run(['git','clone','-q',str(bundle),str(clone)],check=True)
                commits=git(clone,'rev-list','--reverse','--first-parent','HEAD').decode().splitlines()
                trees=[set(git(clone,'ls-tree','-r','--name-only',rev).decode().splitlines()) for rev in commits]
                scored=next(i for i,tr in enumerate(trees) if tr.intersection(held))
                frozen=next(i for i,tr in enumerate(trees) if set(forecasts)<=tr)
                assert frozen<scored,e
                names=set(z.namelist());mirror=a.repository/'experiments'/e
                for name in set(held).intersection(names):
                    assert z.read(name)==git(clone,'show','HEAD:'+name)==(mirror/name).read_bytes()
                for name in forecasts:
                    archive=z.read(name);x=git(clone,'show',commits[frozen]+':'+name)
                    assert x==archive==(mirror/name).read_bytes()
                    rows.append(dict(experiment=e,batch=batch,table=name,sha256=sha(x),frozen_commit=commits[frozen],
                                     first_held_commit=commits[scored],result_head=commits[-1]))
    write(a.output,rows)
if __name__=='__main__':main()
