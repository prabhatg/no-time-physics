"""Reproduce the frozen score with published input files. The scorer reads no route labels."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from materialize_inputs import materialize
import replay as receipts

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
source = parser.add_mutually_exclusive_group(required=True)
source.add_argument('--repo', type=Path, help='public project clone containing both B revisions')
source.add_argument('--inputs', type=Path, help='output of materialize_inputs.py for offline replay')
args = parser.parse_args()
env = dict(os.environ, OPENBLAS_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
manifest = json.loads((root/'public-instrument-sources.json').read_text())
with tempfile.TemporaryDirectory() as temporary:
    work = Path(temporary)
    if args.repo:
        materialize(args.repo.resolve(), work)
        inputs = work
    else:
        inputs = args.inputs.resolve()
    for name, row in manifest.items():
        if hashlib.sha256((inputs/name).read_bytes()).hexdigest() != row['sha256']:
            raise ValueError('Input hash mismatch: ' + name)
    instrument = inputs/'instrument'
    b_forecast = (instrument/'forecast-agent-b/b-forecast.json').read_bytes()
    b_salt = (instrument/'forecast-agent-b/b-forecast-salt.txt').read_text().strip()
    if hashlib.sha256(bytes.fromhex(b_salt) + b_forecast).hexdigest() != receipts.B_FORECAST:
        raise ValueError('Published B forecast opening differs from the commitment')
    frozen = json.loads((root/'source-history.json').read_text())['A_source_files']
    for name in ('v2/forecast.json','v2/score.py'):
        if hashlib.sha256((root/name).read_bytes()).hexdigest() != frozen[name]['sha256']:
            raise ValueError('Frozen A bytes differ: ' + name)
    command = [sys.executable,root/'v2/score.py',
               '--forecast',root/'v2/forecast.json','--forecast-sha256',receipts.FORECAST,
               '--held',instrument/'held/held.json','--held-sha256',receipts.HELD,
               '--events',instrument/'held/held-events.tsv.gz','--events-uncompressed-sha256',receipts.EVENTS,
               '--provenance',instrument/'held/held-provenance.json','--codes',instrument/'codes.json',
               '--seeds',instrument/'reveal/SEEDS.json','--revealed-config',instrument/'reveal/config.json',
               '--forecast-commit',receipts.A,'--config-sha256',receipts.CONFIG,
               '--a-commitment',receipts.A_COIN,'--b-commitment',receipts.B_COIN]
    reproduced = subprocess.check_output(command, cwd=work, env=env)
    if json.loads(reproduced) != json.loads((root/'score.json').read_bytes()):
        raise RuntimeError('Replayed score differs from the archived result')
print(f'PASS {len(manifest)} public instrument artifacts; forecast and coin openings; 330000 issues; exact score JSON')
