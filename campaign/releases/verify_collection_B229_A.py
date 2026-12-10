"""Replay B229 through T608 in the extracted collection or a repository checkout."""
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def check(ok, label):
    if not ok:
        raise ValueError(label)

def run():
    check(__debug__, 'Use Python without -O')
    if Path('SHA256SUMS').is_file() and not Path('.git').exists():
        for line in Path('SHA256SUMS').read_text().splitlines():
            claimed, path = line.split('  ', 1)
            check(digest(path) == claimed, path)
    release = Path('campaign/releases')
    peer = Path('campaign/agent-a/peer/PROBE-0025')
    with (release/'B229.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))[:3]
    required = [('T606','PROBE-0025'), ('T607','LAW-0044'), ('T608','LAW-0045')]
    check([(r['canonical_id'], r['lane_id']) for r in rows] == required, 'Study order')
    for row in rows:
        lane, code = row['lane_id'], row['canonical_id']
        filename = Path(row['archive'])
        check(row['batch']=='B229' and digest(filename)==row['archive_sha256'], code)
        with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(filename) as z:
            z.extractall(tmp)
            if code == 'T606':
                receipt = json.loads((release/'T606-exact.json').read_text())
                check(receipt['result']=='PASS' and receipt['mode']=='exact', 'T606 receipt')
                report = subprocess.check_output([sys.executable, '-B', str(peer/'recount.py'), str(Path(tmp)/lane)])
                check(report == (peer/'recount.txt').read_bytes(), 'T606 held recount')
                print('T606 independent commissioning and held recount matched byte for byte.')
            else:
                log = subprocess.check_output(['sh', 'replay.sh'],cwd=tmp,text=True)
                check(log.strip().endswith(lane+' clean replay passed'), code+' replay')
                if code=='T608':
                    with (Path(tmp)/'scores.csv').open(newline='') as f:
                        scores=list(csv.DictReader(f))
                    failures=[r['field'] for r in scores if r['status']=='FAIL']
                    check(len(scores)==672 and failures==['recovery']*30, 'T608 failure set')
                    print('T608 reproduced all 30 failed recovery predictions.')
                print(code,log.splitlines()[-1])
    print('B229 through T608 verified. All three original archive checksums matched.')

if __name__=='__main__':
    run()
