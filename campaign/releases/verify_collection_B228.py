"""B228 offline replay. Run from the repository or extracted collection."""
import csv
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def replay(row):
    lane, code = row['lane_id'], row['canonical_id']
    arc = Path(row['archive'])
    check(digest(arc) == row['archive_sha256'], f'Archive mismatch for {code}')
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(arc) as z:
        z.extractall(tmp)
        if code == 'T603':
            src = Path(tmp) / lane
            subprocess.run([sys.executable, '-B', 'score.py', 'inputs/register.json',
                            'inputs/readings.json', 'rerun.json'], cwd=src, check=True)
            check((src/'score.json').read_bytes() == (src/'rerun.json').read_bytes(),
                  'T603 registered score differs')
            print('T603 score reproduced byte for byte, original incomplete result preserved.')
        else:
            log = subprocess.check_output(['sh', 'replay.sh'], cwd=tmp, text=True)
            check(log.strip().endswith(lane + ' clean replay passed'), lane+' missing success marker')
            print(code, log.splitlines()[-1])


def main():
    if Path('SHA256SUMS').exists() and not Path('.git').exists():
        for line in Path('SHA256SUMS').read_text().splitlines():
            expected, name = line.split('  ', 1)
            check(digest(Path(name)) == expected, 'Collection mismatch for '+name)
    with open('campaign/releases/B228.csv', newline='') as f:
        rows = list(csv.DictReader(f))
    expected = [('PROBE-0024','T603'), ('LAW-0040','T604'), ('LAW-0041','G650'),
                ('LAW-0042','T605'), ('LAW-0043','G651')]
    check([(r['lane_id'],r['canonical_id']) for r in rows] == expected
          and all(r['batch']=='B228' for r in rows), 'Unexpected B228 mapping')
    for row in rows:
        replay(row)
    print('B228 verified five original archives and five replays.')


if __name__ == '__main__':
    main()
