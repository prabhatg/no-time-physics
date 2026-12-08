"""Verify pre-score hashes and regenerate the public numerical tables independently."""
from pathlib import Path
import subprocess,tempfile,sys,csv,json,hashlib,math
root=Path(__file__).resolve().parent
locked=json.loads((root/'locks.json').read_text())
for name,value in locked['sha256'].items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==value,name
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)
    subprocess.run(['git','init','-q',str(out/'audit')],check=True)
    ref=subprocess.check_output(['git','bundle','list-heads',str(root/'lock_history.bundle')],text=True).split()
    assert ref[0]==locked['commit']
    subprocess.run(['git','-C',str(out/'audit'),'fetch','-q',str(root/'lock_history.bundle'),ref[1]],check=True)
    for name in locked['sha256']:
        assert (root/name).read_bytes()==subprocess.check_output(['git','-C',str(out/'audit'),'show','FETCH_HEAD:'+name])
    for cmd in ['calibrate.py','predict.py','measure.py','figure.py']:subprocess.run([sys.executable,str(root/cmd),str(out)],check=True)
    def table(p):
        with p.open() as f:return list(csv.reader(f))
    for p in sorted(out.glob('*.csv')):
        a,b=table(p),table(root/p.name); assert len(a)==len(b),p
        for r1,r2 in zip(a,b):
            assert len(r1)==len(r2)
            for u,v in zip(r1,r2):
                if u!=v: assert math.isclose(float(u),float(v),abs_tol=1e-9,rel_tol=1e-9),(p,u,v)
    assert (out/'figure.svg').read_bytes()==(root/'figure.svg').read_bytes()
    print(f'{root.name}: {len(table(out/"checks.csv"))-1} checks, clean replay and original Git lock verified.')
