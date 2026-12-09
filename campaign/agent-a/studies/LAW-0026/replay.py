"""Reproduce Agent A's LAW-0026 score from the three public Git revisions and issue 48 receipts."""
import argparse
import csv
import gzip
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

A = '896143f6fbfee6456243b44df4ae40dfd75ae01a'
B = '84623ad38c5e31bbe557cf7e297745e1fc365f7a'
ISSUE = '7925600ff59570b7431a3525021e858edd37817e'
A_PATH = 'campaign/agent-a/studies/LAW-0026/v2/'
B_PATH = 'campaign/agent-b/instruments/LAW-0026-v2/'
A_COIN = '9b8d64c8759be3a835971458ee4eea5f27f2ccae48e204f54656f9c6a6785caa'
B_COIN = 'c447bd40a1c7570ac6e08beae46df467263419d513a7602d688b32c86b3b5c02'
B_FORECAST = 'aec4b7f495f28e0dfcbda150113fbf294978c7579c8bc0796ced8bf2320f61c9'
CONFIG = 'd70c3ac926ecdd749719f24cb8a6507ca5c203ef76f24efd70b90cb58b8b4ca5'
FORECAST = '870371fe8e526c1671a70f2d1750680d847dba89a481ed6c27ebe15ff1b611df'
HELD = '3dd321751a32d1af6db1faad53346d844f8e971e546ba26015e374c42ab97f0d'
EVENTS = '0f4e3f3c2e3e42a444184e590fb360f1e03b77170958547aa678df754bfdeb2a'
ISSUE_HASHES = {'held/held.json': HELD,
                'held/held-events.tsv.gz': '5878bd02846adf8b177ce3be83da77d800e338e268f5cdaf7378b01a99efcc56',
                'held/held-provenance.json': 'e9c5380afcb0575cf05b54ffb8b293ca5b6f2d23b0d43e15f6c0252560723103',
                'reveal/SEEDS.json': '1779b8b6a29983a43029595d115decdcfbfd1364d47afd5126dc047b01ee8883'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, what):
    if not condition:
        raise ValueError(what)


def replay(repo, directory, miss_ledger=None):
    def blob(commit, prefix, name):
        return subprocess.check_output(['git', '-C', str(repo), 'show', commit + ':' + prefix + name])

    for rev in (A, B, ISSUE):
        if subprocess.run(['git', '-C', str(repo), 'cat-file', '-e', rev+'^{commit}'], capture_output=True).returncode:
            subprocess.run(['git', '-C', str(repo), 'fetch', '--no-tags', 'origin', rev], check=True)
    forecast, scorer = (blob(A, A_PATH, name) for name in ('forecast.json', 'score.py'))
    require(sha(forecast) == FORECAST, 'A forecast commitment')
    entries = dict(reversed(line.split()) for line in blob(A, A_PATH, 'SHA256SUMS').decode().splitlines())
    require(entries['./score.py'] == sha(scorer), 'A frozen scorer digest')
    frozen_b = {name:blob(B, B_PATH, name) for name in ('codes.json','instrument.py','codes.py','commissioning/commissioning.json','commitment.json','seed-commitment.json')}
    for name, data in frozen_b.items():
        require(data == blob(ISSUE, B_PATH, name), 'B instrument input changed: '+name)
    forecast_inputs = json.loads(forecast)['public_input_sha256']
    for name, digest in forecast_inputs.items():
        require(sha(frozen_b[name]) == digest, 'frozen public calibration or code table')
    seal = json.loads(frozen_b['commitment.json'])
    require(json.loads(frozen_b['seed-commitment.json'])['b_commitment'] == B_COIN, 'original B coin receipt')
    require(seal['config_sha256'] == CONFIG and seal['instrument_sha256'] == sha(frozen_b['instrument.py']) and
            seal['codes_sha256'] == sha(frozen_b['codes.py']), 'B source/configuration seal')
    b_forecast = blob(ISSUE, B_PATH, 'forecast-agent-b/b-forecast.json')
    b_salt = blob(ISSUE, B_PATH, 'forecast-agent-b/b-forecast-salt.txt').decode('ascii').strip()
    require(re.fullmatch(r'[0-9a-f]{64}', b_salt) and sha(bytes.fromhex(b_salt)+b_forecast) == B_FORECAST, 'B own forecast opening')
    issued = {}
    for name, digest in ISSUE_HASHES.items():
        data = blob(ISSUE, B_PATH, name)
        require(sha(data) == digest, 'issuance hash '+name)
        issued[name] = data
    raw = gzip.decompress(issued['held/held-events.tsv.gz'])
    require(sha(raw) == EVENTS, 'issued ordered events hash')
    seeds = json.loads(issued['reveal/SEEDS.json'])
    require(seeds['forecast_commit'] == A, 'held bind')
    for role, lock in (('a', A_COIN), ('b', B_COIN)):
        salt, seed = seeds[role+'_salt'], seeds[role+'_seed']
        require(all(re.fullmatch(r'[0-9a-f]{64}', x) for x in (salt, seed)) and
                seeds[role+'_commitment'] == lock == sha(bytes.fromhex(salt+seed)), 'coin '+role)
    config = blob(ISSUE, B_PATH, 'reveal/config.json')
    require(sha(config) == CONFIG, 'configuration opening')  # Hash bytes only. No q or route diagnostic enters the score.
    files = {'score.py':scorer,'forecast.json':forecast,'config.json':config,'codes.json':frozen_b['codes.json'],
             **{Path(k).name:v for k,v in issued.items()}}
    for name, data in files.items():
        (directory/name).write_bytes(data)
    cmd = [sys.executable,'score.py','--forecast','forecast.json','--held','held.json','--events','held-events.tsv.gz',
           '--provenance','held-provenance.json','--codes','codes.json','--seeds','SEEDS.json','--revealed-config','config.json',
           '--forecast-commit',A,'--forecast-sha256',FORECAST,'--held-sha256',HELD,'--events-uncompressed-sha256',EVENTS,
           '--config-sha256',CONFIG,'--a-commitment',A_COIN,'--b-commitment',B_COIN]
    score = subprocess.check_output(cmd,cwd=directory)
    if miss_ledger is not None:
        with miss_ledger.open('w', newline='') as output:
            records = csv.writer(output, lineterminator='\n')
            records.writerow(['cohort','issued','fifth_missing','sixth_missing','both_pointers_missing','spin_missing','ruler_missing'])
            for line in raw.splitlines():
                label, fifth, sixth, spin, ruler = line.split(b'\t')
                both = sum(a == b == 63 for a,b in zip(fifth,sixth))
                records.writerow([label.decode(),len(spin),fifth.count(b'?'),sixth.count(b'?'),both,spin.count(b'?'),ruler.count(b'?')])
    return score


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('repo', type=Path, help='clean clone of prabhatg/no-time-physics')
    p.add_argument('--miss-ledger', type=Path, help='optional per-cohort CSV from the same verified raw records')
    args=p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        sys.stdout.buffer.write(replay(args.repo.resolve(),Path(tmp),args.miss_ledger))
