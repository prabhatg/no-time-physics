"""Verify the original pre-score Git objects and replay into a fresh output directory."""
import csv,hashlib,json,os,subprocess,sys,tempfile
from pathlib import Path
from math import isclose
ROOT=Path(__file__).resolve().parent

def oid(kind,b):
    return hashlib.sha1(f'{kind} {len(b)}\0'.encode()+b).hexdigest()
def locks():
    previous=None
    for c in json.loads((ROOT/'locks.json').read_text())['commits']:
        tree=b''
        for name,h in sorted(c['sha256'].items()):
            b=(ROOT/name).read_bytes()
            if hashlib.sha256(b).hexdigest()!=h:raise ValueError('Frozen input changed: '+name)
            tree+=b'100644 '+name.encode()+b'\0'+bytes.fromhex(oid('blob',b))
        body=c['body'].encode()
        assert oid('tree',tree)==c['tree'] and body.startswith(f"tree {c['tree']}\n".encode())
        assert oid('commit',body)==c['commit']
        if previous:assert f'parent {previous}\n'.encode() in body
        previous=c['commit']
def table(a,b):
    with a.open(newline='') as x,b.open(newline='') as y:
        xx,yy=list(csv.reader(x)),list(csv.reader(y))
    assert len(xx)==len(yy)
    for i,(r,s) in enumerate(zip(xx,yy)):
        assert len(r)==len(s)
        for p,q in zip(r,s):
            if p==q:continue
            try: ok=isclose(float(p),float(q),abs_tol=2e-9,rel_tol=2e-9)
            except ValueError:ok=False
            if not ok:raise ValueError(f'{a.name}:{i}: {p} differs from {q}')
def main():
    locks()
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp);env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',MPLCONFIGDIR=str(out/'mpl'))
        for s in ('predict.py','measure.py','figure.py'):
            subprocess.run([sys.executable,str(ROOT/s),str(out)],check=True,env=env)
        for f in out.glob('*.csv'):table(ROOT/f.name,f)
        c=list(csv.DictReader((out/'checks.csv').open()));assert c and all(x['pass']=='1' for x in c)
        assert len((out/'figure.svg').read_bytes())>1000
        print(f"{len(c)} checks passed; original pre-score commits and fresh tables verified.")
if __name__=='__main__':main()
