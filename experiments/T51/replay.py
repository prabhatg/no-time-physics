"""Recompute both stages in isolation and verify the release tables."""
from pathlib import Path
import tempfile,subprocess,sys,hashlib,json,csv,math,os
root=Path(__file__).resolve().parent
flags=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
locks=json.loads((root/'locks.json').read_text())
for f,h in locks['sha256'].items():
    if hashlib.sha256((root/f).read_bytes()).hexdigest()!=h:raise RuntimeError('Frozen file changed: '+f)
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)
    for program in ('predict.py','score.py'):subprocess.run([sys.executable,str(root/program),tmp],env=flags,check=True)
    for f in sorted(d.iterdir()):
        ref=root/f.name
        if ref.read_bytes()==f.read_bytes():continue
        if f.suffix!='.csv':raise RuntimeError(f.name)
        with f.open() as a,ref.open() as b:
            aa=list(csv.reader(a));bb=list(csv.reader(b))
        assert len(aa)==len(bb) and aa[0]==bb[0]
        for x,y in zip(aa,bb):
            assert len(x)==len(y)
            for u,v in zip(x,y):
                if u==v:continue
                if not math.isclose(float(u),float(v),rel_tol=2e-9,abs_tol=2e-10):raise ValueError((f.name,u,v))
print('Fresh forecast, scored records, checks and figure verified.')
