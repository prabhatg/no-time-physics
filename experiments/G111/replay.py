"""Verify pre-score source then regenerate forecasts, instrument data and checks in a fresh directory."""
import hashlib,json,subprocess,sys,tempfile,csv,math
from pathlib import Path
p=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent
def same(a,b):
    if a==b:return True
    try:return math.isclose(float(a),float(b),rel_tol=2e-8,abs_tol=1e-9)
    except ValueError:return False
lock=json.loads((p/'locks.json').read_text())
for f,h in lock['sha256'].items():
    if hashlib.sha256((p/f).read_bytes()).hexdigest()!=h:raise SystemExit(f+' lock mismatch')
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)
    subprocess.run(['git','clone','--quiet',str(p/'lock_history.bundle'),str(out/'history'),'-b','forecast'],check=True)
    assert subprocess.check_output(['git','-C',str(out/'history'),'rev-parse','HEAD'],text=True).strip()==lock['commit']
    for f in lock['sha256']: assert (out/'history'/f).read_bytes()==(p/f).read_bytes()
    for prog in ('predict.py','observe.py'):subprocess.run([sys.executable,'-B',str(p/prog),tmp],check=True)
    for actual in sorted(out.glob('*')):
        if not actual.is_file():continue
        ref=p/actual.name
        if actual.suffix=='.csv':
            with actual.open() as f,ref.open() as g:
                for x,y in zip(csv.reader(f),csv.reader(g),strict=True):
                    if len(x)!=len(y) or not all(same(a,b) for a,b in zip(x,y)):raise SystemExit('Replay difference: '+actual.name)
        elif actual.read_bytes()!=ref.read_bytes():raise SystemExit('Replay difference: '+actual.name)
    print('Verified pre-score history, forecasts, numerical observations, controls and figure.')
