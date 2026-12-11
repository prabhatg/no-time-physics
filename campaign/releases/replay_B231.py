"""Run from a collection root, or from the repository. No network calls."""
import csv,sys,subprocess,tempfile,zipfile
from pathlib import Path
from hashlib import sha256

def rows(p):
    with Path(p).open() as f:
        return list(csv.DictReader(f))

def verify():
    if not __debug__:
        raise RuntimeError('Assertions required')
    manifest=rows('campaign/releases/B231.csv')
    assert [r['canonical_id'] for r in manifest]==['T613','T614','T615','T616','T617']
    for r in manifest:
        z=Path(r['archive'])
        assert sha256(z.read_bytes()).hexdigest()==r['archive_sha256']
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(z) as arc:
                assert all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in arc.namelist())
                arc.extractall(tmp)
            base=Path(tmp)
            if r['canonical_id']=='T615':
                study=base/'PROBE-0028'
                data=subprocess.check_output([sys.executable,'post-score/replay.py',base/'generated'],cwd=study)
                assert b'ALL HOLD' in data
                for key,script in [('ring-rule','tiers'),('zeeman-1915','addition')]:
                    p=Path('campaign/agent-b/corrections/PROBE-0028-'+key)/script
                    test=base/(script+'.json')
                    subprocess.check_output([sys.executable,'-B',p.with_suffix('.py'),study,test])
                    assert test.read_bytes()==p.with_suffix('.json').read_bytes()
            else:
                assert subprocess.check_output(['sh','replay.sh'],cwd=base)==(base/'replay.log').read_bytes()
            print(r['canonical_id'],r['lane_id'],'archive and replay passed',flush=True)

if __name__=='__main__':
    verify()
