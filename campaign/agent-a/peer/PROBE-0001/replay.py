"""Rebuild and verify both Agent A pre-outcome forecasts using Agent B's pinned public inputs."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
REV = 'c2dafb3d93adf0f1351f7548809ec8ff179043b3'
PREFIX = 'campaign/agent-b/probes/PROBE-0001/'
DOMAIN = b'no-time-physics/PROBE-0001/Agent-A/case-forecast/v1\0'
paths = {
    'contract.md':'contract.md','commitments.json':'commitments.json',
    'prediction.schema.json':'schema/prediction.schema.json',
    **{n:'prediction-inputs/'+n for n in ('derived-draws.npz','derived-inputs.json','raw-counts.json')},
}
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo',type=Path,default=Path.cwd(),help='Git checkout with the pinned peer commit; fetch it by SHA first')
parser.add_argument('--inputs',type=Path,help='Alternatively use these six pre-downloaded, hash-checked prediction inputs')
args=parser.parse_args()
with tempfile.TemporaryDirectory() as path:
    t=Path(path); inputs=t/'inputs'; inputs.mkdir()
    for name,remote in paths.items():
        data=(args.inputs/name).read_bytes() if args.inputs else subprocess.check_output(['git','-C',str(args.repo),'show',REV+':'+PREFIX+remote])
        (inputs/name).write_bytes(data)
    for name,adapter,desc in [('primary','forecast_holdout.py','commitment.public.json'),('sublevel','forecast_clarified.py','sublevel-clarified-commitment.json')]:
        expected=(ROOT/(name+'-forecast.json')).read_bytes()
        hashes=json.loads(expected)['input_sha256']
        for f in inputs.iterdir():assert hashlib.sha256(f.read_bytes()).hexdigest()==hashes[f.name]
        shutil.copy2(ROOT/adapter,t/'forecast_holdout.py')
        shutil.copy2(ROOT/'spin_apparatus.py',t/'spin_apparatus.py')
        env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
        subprocess.run([sys.executable,str(t/'forecast_holdout.py')],check=True,env=env)
        content=json.loads((t/'forecast-draft.json').read_text())
        payload=(json.dumps(content,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
        assert payload==expected, name+' numerical replay changed'
        salt=bytes.fromhex((ROOT/(name+'-salt.hex')).read_text().strip())
        assert len(salt)==32
        digest=hashlib.sha256(DOMAIN+salt+payload).hexdigest()
        assert digest==json.loads((ROOT/desc).read_text())['commitment']
        print(name,'pre-outcome forecast and salt verified',digest)
