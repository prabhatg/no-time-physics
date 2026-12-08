"""Check independently that the numerical forecast existed in a commit without held data."""
from pathlib import Path
import subprocess,tempfile,zipfile,sys
def git(loc,*cmd):
    return subprocess.check_output(['git','-C',str(loc),*cmd],stderr=subprocess.STDOUT)
def run():
    stages=Path(sys.argv[1])
    for n,ids,pred,held in [(43,'T132 T133 T134 G196 G197','forecast.csv.gz','raw-outputs.csv'),
              (44,'T135 T136 G198 G199 G200','predictions.csv','observations.csv'),
              (45,'T137 T138 T139 G201 G202','predictions.csv','observations.csv'),
              (46,'T140 T141 G203 G204 G205','predictions.csv','observations.csv')]:
        for id in ids.split():
            raw=stages/'project'/f'{id}_experiment.zip'
            assert raw.is_file(),raw
            with zipfile.ZipFile(raw) as z,tempfile.TemporaryDirectory() as d:
                d=Path(d);hist=d/'history.bundle';hist.write_bytes(z.read('history.bundle'))
                subprocess.check_call(['git','clone','-q',str(hist),str(d/'tree')])
                t=d/'tree';commits=git(t,'rev-list','--first-parent','--reverse','HEAD').decode().splitlines()
                first=None
                for rev in commits:
                    files=git(t,'ls-tree','-r','--name-only',rev).decode().splitlines()
                    if pred in files and held not in files:first=rev;break
                assert first,id
                assert git(t,'show',first+':'+pred)==z.read(pred),(id,'forecast revised')
                assert git(t,'show','HEAD:'+held)==z.read(held),id
                print(id,first,len(commits))
if __name__=='__main__':run()
