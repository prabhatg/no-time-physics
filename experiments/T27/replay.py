"""Reproduce all packet predictions, detector experiments, and convergence tests."""
import csv,os,subprocess,sys,tempfile
from pathlib import Path
from math import isclose
ROOT=Path(__file__).resolve().parent

def compare(p,q):
    with p.open(newline='') as a,q.open(newline='') as b:
        old=list(csv.reader(a));new=list(csv.reader(b))
    if len(old)!=len(new) or old[0]!=new[0]:raise ValueError(f'{p.name}: mismatch in table structure')
    for i,(x,y) in enumerate(zip(old,new)):
        if len(x)!=len(y):raise ValueError(f'{p.name}: wrong column count')
        for j,(s,t) in enumerate(zip(x,y)):
            if s==t:continue
            try:ok=isclose(float(s),float(t),abs_tol=2e-9,rel_tol=1e-9)
            except ValueError:ok=False
            if not ok:raise ValueError(f'{p.name}:{i}:{j} {s} != {t}')

def run():
    for manifest in ('protocol.sha256','prediction_lock.sha256'):
        subprocess.run(['sha256sum','-c',manifest],cwd=ROOT,check=True)
    with tempfile.TemporaryDirectory(prefix='T27-replay-') as tmp:
        out=Path(tmp);env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',
                             OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',MPLCONFIGDIR=str(out/'mpl'))
        for script,cmd in [('predict.py',['--out',out]),('score.py',['--lock-dir',out,'--out',out]),
                           ('figure.py',['--data',out,'--out',out/'T27.svg'])]:
            subprocess.run([sys.executable,str(ROOT/script),*map(str,cmd)],env=env,check=True)
        for f in ROOT.glob('*.csv'):compare(f,out/f.name)
        if (out/'T27.svg').stat().st_size<1000:raise ValueError('Empty replay figure')
    print('T27 complete replay passed.')
if __name__=='__main__':run()
