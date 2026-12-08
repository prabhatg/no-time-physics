"""Verify frozen inputs and compare every rebuilt table from a temporary clean output."""
import csv,hashlib,json,math,os,subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
manifest=json.loads((root/'locks.json').read_text())
for name,digest in manifest['sha256'].items():
    if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:
        raise RuntimeError('Frozen input or forecast changed: '+name)
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d)
    subprocess.run([sys.executable,str(root/'predict.py'),'--out',d],env=env,check=True)
    subprocess.run([sys.executable,str(root/'score.py'),'--out',d,'--forecast',d],env=env,check=True)
    produced={x.name for x in tmp.glob('*.csv')}
    references={x.name for x in root.glob('*.csv')}
    inherited={x for x in references if x.endswith('_calibration.csv') and x.startswith(('G101_','T38_','G102_'))}
    if produced!=references-inherited:raise RuntimeError(f'Table coverage mismatch: {produced^references^inherited}')
    for name in sorted(produced):
        with (root/name).open() as f,(tmp/name).open() as g:
            saved,fresh=list(csv.reader(f)),list(csv.reader(g))
        assert len(saved)==len(fresh) and saved[0]==fresh[0],name
        for a,b in zip(saved[1:],fresh[1:]):
            assert len(a)==len(b),name
            for i,(x,y) in enumerate(zip(a,b)):
                if x!=y:
                    assert math.isclose(float(x),float(y),rel_tol=1e-9,abs_tol=1e-10),(name,i,x,y)
    assert (tmp/'figure.svg').stat().st_size>1000
    print('Frozen SHA-256 verified; all '+str(len(produced))+' generated tables reproduced from fresh output.')
