"""Verify all five Agent A reports, optionally also the three opened B reports."""
import hashlib,json,re,subprocess,sys
from pathlib import Path
p=Path(__file__).resolve().parent
read=lambda f: json.loads(f.read_text())
salts=read(p/'salts.json')
committed=read(p/'hashes.json')
assert set(committed)==set(salts)=={'energy','count','calls','alt-energy','alt-count'}
assert len(set(salts.values()))==5

def verify(file,salt,digest):
    assert re.fullmatch('[0-9a-f]{64}',salt)
    assert hashlib.sha256(salt.encode('ascii')+file.read_bytes()).hexdigest()==digest
    read(file)

for key,salt in salts.items():
    verify(p/(key+'.json'),salt,committed[key])
cmd=[sys.executable,p.parent/'compare.py']+[p/(n+'.json') for n in ('energy','count','alt-energy','alt-count')]
assert subprocess.check_output(cmd)==(p/'numeric-check.json').read_bytes()
print('Five Agent A forecasts and their numerical comparison verified.')
if len(sys.argv)==2:
    b=Path(sys.argv[1])
    reports=b/'forecasts/agent-b'
    other=read(reports/'salts.json')['salts']
    h=read(b/'sealing/forecast-commitments-agent-b.json')
    assert {n+'.json':k for n,k in committed.items()}==read(b/'forecasts/agent-a-commitments.json')['commitments']
    for key in ('energy','count','calls'):
        name=key+'.json'
        verify(reports/name,other[key],h[key]['sha256'])
        assert (p/name).read_bytes()==(reports/name).read_bytes()
    print('Agent B commitment record and three identical primary forecasts verified.')
