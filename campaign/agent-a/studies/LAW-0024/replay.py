"""Rebuild the complete mechanical commissioning and held acquisition from the reveal."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
root=Path(__file__).resolve().parent
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def compare(actual,reference):
    if sha(actual)!=sha(reference):
        raise SystemExit(f'Replay mismatch: {actual.name}')
    print(f'PASS {reference.name}', flush=True)
with tempfile.TemporaryDirectory() as d:
    scratch=Path(d)
    for name in ('apparatus.py','model.py','forecast.py','score.py','plot.py','reveal.json','verify_apparatus.py','wall_ledger.py'):
        shutil.copyfile(root/name,scratch/name)
    env={**os.environ,'OPENBLAS_NUM_THREADS':'1'}
    def run(*args):
        subprocess.run([sys.executable,*args],check=True,cwd=scratch,env=env)
    import json
    stamp=json.loads((root/'calibrate-provenance.json').read_text())
    if sha(scratch/'reveal.json')!=stamp['config_sha256']:
        raise SystemExit('Reveal misses pre-acquisition commitment')
    print('PASS commitment to seed, salt and route mixture',flush=True)
    for mode in ('calibrate','held'):
        run('apparatus.py',mode,'reveal.json','.')
        for suffix in ('.json','-provenance.json','-issued.tsv.gz'):
            dest='measurement.json' if mode=='held' and suffix=='.json' else mode+suffix
            compare(scratch/(mode+suffix),root/dest)
    # The audit rebuilds counts from archived per-shot symbols independently.
    for mode, reference in [('calibrate','calibration-reveal-audit.json'),('held','held-audit.json')]:
        data=subprocess.check_output([sys.executable,'verify_apparatus.py',mode,'.','--config','reveal.json'],
                                     cwd=scratch,env=env)
        (scratch/reference).write_bytes(data)
        compare(scratch/reference,root/reference)
    (scratch/'wall-ledger.json').write_bytes(subprocess.check_output(
        [sys.executable,'wall_ledger.py'],cwd=scratch,env=env))
    compare(scratch/'wall-ledger.json',root/'wall-ledger.json')
    shutil.copyfile(scratch/'held.json',scratch/'measurement.json')
    for script,file in [('forecast.py','forecast.json'),('score.py','score.json'),('plot.py','figure.svg')]:
        run(script)
        compare(scratch/file,root/file)
