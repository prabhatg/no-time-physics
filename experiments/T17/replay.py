"""Regenerate training data, held-out predictions, physics scores and figure in a fresh directory."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import csv
from math import isclose
ROOT=Path(__file__).resolve().parent

def compare(old,new):
    with old.open(newline='') as a,new.open(newline='') as b:
        xs=list(csv.reader(a));ys=list(csv.reader(b))
    if len(xs)!=len(ys) or xs[0]!=ys[0]:
        raise ValueError(f'{old.name}: table changed')
    for i,(x,y) in enumerate(zip(xs,ys),1):
        if len(x)!=len(y):
            raise ValueError(f'{old.name}:{i}: columns changed')
        for j,(p,q) in enumerate(zip(x,y)):
            if p==q: continue
            try: ok=isclose(float(p),float(q),rel_tol=1e-8,abs_tol=1e-9)
            except ValueError: ok=False
            if not ok: raise ValueError(f'{old.name}:{i}:{j}: {p} vs {q}')

def main():
    subprocess.run(['sha256sum','-c','protocol.sha256'],check=True,cwd=ROOT)
    subprocess.run(['sha256sum','-c','forecast_lock.sha256'],check=True,cwd=ROOT)
    with TemporaryDirectory(prefix='T17-replay-') as tmp:
        out=Path(tmp)
        env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
                 MPLCONFIGDIR=str(out/'mpl'))
        for name,args in [('freeze.py',['--out',out]),('score.py',['--lock-dir',out,'--out',out]),
                          ('figure.py',['--data',out,'--out',out/'T17.svg'])]:
            subprocess.run([sys.executable,str(ROOT/name),*map(str,args)],env=env,check=True)
        for path in sorted(ROOT.glob('*.csv')):
            compare(path,out/path.name)
        if (out/'T17.svg').stat().st_size<1000:
            raise ValueError('Empty figure.')
    print('T17 training, held-out predictions, failed primary, instrument checks and fixture replayed.')

if __name__=='__main__':main()
