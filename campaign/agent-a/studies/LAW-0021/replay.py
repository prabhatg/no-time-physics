"""Regenerate from calibration and acquisition seeds into a fresh directory."""
from pathlib import Path
import hashlib, subprocess, sys, tempfile, shutil, json
base=Path(__file__).resolve().parent
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def match(a,b):
    if digest(a)!=digest(b): raise SystemExit(f'byte mismatch: {a.name}')
    print(f'{a.name} {digest(a)} reproduced')
def run(*args): subprocess.run([sys.executable,*map(str,args)],check=True)
freeze=json.loads((base/'apparatus/apparatus-freeze.json').read_text())
assert digest(base/'apparatus/acquire.py')==freeze['sha256_of_acquire_py']
assert digest(base/'apparatus/audit_ledger.py')==freeze['sha256_of_audit_py']
assert hashlib.sha256(bytes.fromhex((base/'raw/held-seed.hex').read_text())).hexdigest()==freeze['sha256_of_seed_bytes']
with tempfile.TemporaryDirectory() as tmp:
    wd=Path(tmp)
    for py in ['calibrate.py','forecast.py','score.py','plot.py']:
        shutil.copy(base/py,wd/py)
    run(wd/'calibrate.py'); run(wd/'forecast.py')
    for name in ('standards.json','position-counts.npz','frozen-forecast.json'):
        match(base/name,wd/name)
    raw=wd/'new-raw'
    run(base/'apparatus/acquire.py','--seed',base/'raw/held-seed.hex','--output',raw)
    run(base/'apparatus/audit_ledger.py',raw)
    for name in ('held.json','issued.npz'): match(base/'raw'/name,raw/name)
    run(wd/'score.py',raw/'held.json','--out',wd/'score.json')
    run(wd/'plot.py',wd/'score.json',wd/'odd-phases.png')
    for name in ('score.json','odd-phases.png'): match(base/name,wd/name)
