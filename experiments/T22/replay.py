"""Regenerate calibration, predictions, all held-out scores and exact witness."""
from pathlib import Path
import csv,os,subprocess,sys,tempfile
from math import isclose
ROOT=Path(__file__).resolve().parent

def compare(old,new):
    with old.open(newline='') as a,new.open(newline='') as b:
        xs=list(csv.reader(a));ys=list(csv.reader(b))
    if len(xs)!=len(ys) or xs[0]!=ys[0]: raise ValueError(f'{old.name}: table layout differs')
    for i,(x,y) in enumerate(zip(xs,ys),1):
        if len(x)!=len(y):raise ValueError(f'{old.name}:{i}: field count differs')
        for j,(p,q) in enumerate(zip(x,y)):
            if p==q:continue
            try: ok=isclose(float(p),float(q),abs_tol=1e-10,rel_tol=1e-10)
            except ValueError:ok=False
            if not ok:raise ValueError(f'{old.name}:{i}:{j}: {p} != {q}')

def run():
    for manifest in ('protocol.sha256','prediction_lock.sha256'):
        subprocess.run(['sha256sum','-c',manifest],cwd=ROOT,check=True)
    with tempfile.TemporaryDirectory(prefix='T22-replay-') as tmp:
        out=Path(tmp)
        env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',
                 MKL_NUM_THREADS='1',MPLCONFIGDIR=str(out/'mpl'))
        for script,args in [('forecast.py',['--out',out]),('score.py',['--lock-dir',out,'--out',out]),
                            ('exact_loop.py',['--out',out]),('figure.py',['--data',out,'--out',out/'T22.svg'])]:
            subprocess.run([sys.executable,str(ROOT/script),*map(str,args)],check=True,env=env)
        for p in ROOT.glob('*.csv'):compare(p,out/p.name)
        if (out/'T22.svg').stat().st_size<1000:raise ValueError('Missing replay figure.')
    print('T22 predictions, rival, complex scattering and exact loop replay passed.')
if __name__=='__main__':run()
