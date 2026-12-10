"""Replay B229 from the extracted collection or a repository with all five original ZIPs."""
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

def table(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))

def verify_g652(study,peer):
    out = study.parent/'rerun.json'
    subprocess.check_output([sys.executable, '-B', 'score.py','inputs/register.json',
                             'inputs/readings.json',str(out.resolve())],cwd=study)
    check(out.read_bytes()==(study/'score.json').read_bytes(), 'G652 registered score')
    score = json.loads(out.read_bytes())
    check(score['verdict'].startswith('FAIL-TRANSFER') and score['primary_scored']==6
          and len(score['primary_beyond'])==4 and score['control']['flagged'], 'G652 verdict')
    report = subprocess.check_output([sys.executable, '-B', str(peer/'check.py')])
    check(report==(peer/'check.txt').read_bytes(), 'G652 independent score and sensitivities')
    print('G652 reproduced four of six beyond the limit and the independent score audit.')

def run():
    check(__debug__, 'Use Python without -O')
    if not Path('.git').exists():
        for line in Path('SHA256SUMS').read_text().splitlines():
            claimed, path = line.split('  ', 1)
            check(digest(path) == claimed, path)
    release = Path('campaign/releases')
    peer = Path('campaign/agent-a/peer')
    rows = table(release/'B229.csv')
    required = [('T606','PROBE-0025'), ('T607','LAW-0044'), ('T608','LAW-0045'),
                ('G652','PROBE-0026'), ('T609','LAW-0046')]
    check([(r['canonical_id'], r['lane_id']) for r in rows] == required, 'Study order')
    for row in rows:
        lane, code = row['lane_id'], row['canonical_id']
        owner = 'agent-a' if lane.startswith('LAW-') else 'agent-b'
        filename = Path('campaign')/owner/'archives'/(lane+'.zip')
        check(row['batch']=='B229' and row['archive']==str(filename)
              and digest(filename)==row['archive_sha256'], code+' archive')
    for row in rows:
        lane, code = row['lane_id'], row['canonical_id']
        with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(row['archive']) as z:
            z.extractall(tmp)
            root = Path(tmp)
            if code == 'T606':
                receipt = json.loads((release/'T606-exact.json').read_text())
                check(receipt['result']=='PASS' and receipt['mode']=='exact', 'T606 receipt')
                report = subprocess.check_output([sys.executable,'-B',str(peer/lane/'recount.py'),str(root/lane)])
                check(report==(peer/lane/'recount.txt').read_bytes(), 'T606 held recount')
                print('T606 independent commissioning and held recount matched byte for byte.')
            elif code == 'G652':
                verify_g652(root/lane,peer/lane)
            else:
                log = subprocess.check_output(['sh','replay.sh'],cwd=root,text=True)
                check(log.strip().endswith(lane+' clean replay passed'), code+' replay')
                if code == 'T608':
                    scores = table(root/'scores.csv')
                    failures = [r['field'] for r in scores if r['status']=='FAIL']
                    check(len(scores)==672 and failures==['recovery']*30, 'T608 failure set')
                    print('T608 reproduced all 30 failed recovery predictions.')
                if code == 'T609':
                    scores = table(root/'scores.csv')
                    check(len(scores)==320 and all(r['status']=='pass' and
                          abs(float(r['expected'])-float(r['actual']))<1e-10
                          for r in scores), 'T609 population checks')
                    print('T609 matched all 320 predictions under the specified tolerance.')
                print(code, log.splitlines()[-1])
    print('B229 complete. All five original archive checksums matched.')

if __name__=='__main__':
    run()
