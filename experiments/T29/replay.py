import csv,os,subprocess,sys,tempfile
from math import isclose
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def compare(p,q):
    with p.open(newline='') as a,q.open(newline='') as b:
        old,new=list(csv.reader(a)),list(csv.reader(b))
    if len(old)!=len(new) or old[0]!=new[0]:raise ValueError(f'{p.name}: different table')
    for i,(s,t) in enumerate(zip(old,new)):
        if len(s)!=len(t):raise ValueError(f'{p.name}: missing fields')
        for j,(v,w) in enumerate(zip(s,t)):
            if v==w:continue
            try:ok=isclose(float(v),float(w),rel_tol=1e-9,abs_tol=1e-9)
            except ValueError:ok=False
            if not ok:raise ValueError(f'{p.name}:{i}:{j} {v} != {w}')

def main():
    for name in ('protocol.sha256','forecast_lock.sha256'):
        subprocess.run(['sha256sum','-c',name],cwd=ROOT,check=True)
    with tempfile.TemporaryDirectory(prefix='T29-replay-') as temp:
        out=Path(temp);env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',
                                MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',MPLCONFIGDIR=str(out/'mpl'))
        for script,args in [('forecast.py',['--out',out]),('score.py',['--lock-dir',out,'--out',out]),
                            ('figure.py',['--data',out,'--lock-dir',out,'--out',out/'T29.svg'])]:
            subprocess.run([sys.executable,str(ROOT/script),*map(str,args)],env=env,check=True)
        for p in ROOT.glob('*.csv'):
            if not p.name.startswith('T28_'):compare(p,out/p.name)
        if (out/'T29.svg').stat().st_size<1000:raise ValueError('Empty figure')
    print('T29 rest fit, calibration, Fourier forecast and measured Ramsey readouts replay passed.')
if __name__=='__main__':main()
