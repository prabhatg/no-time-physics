"""From the repository or a clean extraction of the T620 collection."""
import csv,sys,subprocess,tempfile,zipfile
from pathlib import Path
from hashlib import sha256

def rows(p):
    with Path(p).open() as f:
        return list(csv.DictReader(f))

def verify():
    if not __debug__: raise RuntimeError('Assertions required')
    records=rows('campaign/releases/B232.csv')[:2]
    assert len(records)==2
    for record,(lane,tag) in zip(records,[('LAW-0055','T618'),('LAW-0056','T619')]):
        z=Path(record['archive'])
        assert (record['lane_id'],record['canonical_id'])==(lane,tag)
        assert sha256(z.read_bytes()).hexdigest()==record['archive_sha256']
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(z) as arc:
                assert all(Path(n).name==n for n in arc.namelist())
                arc.extractall(tmp)
            assert subprocess.check_output(['sh','replay.sh'],cwd=tmp)==(Path(tmp)/'replay.log').read_bytes()
            print(lane,'study archive, formal checks and clean replay passed')
    p=Path('campaign/agent-a/reviews/T617-profile')
    assert subprocess.check_output([sys.executable,p/'profile.py'])==(p/'verified.txt').read_bytes()
    print('T617 review recursion verified')

    p=Path('campaign/agent-a/reviews/PROBE-0031')
    assert subprocess.check_output([sys.executable,p/'ratio.py'])==(p/'verified.txt').read_bytes()
    print('PROBE-0031 arithmetic check verified')

    b=rows('campaign/releases/B232.csv')[2]
    assert (b['lane_id'],b['canonical_id'])==('PROBE-0031','T620')
    z=Path(b['archive'])
    assert sha256(z.read_bytes()).hexdigest()==b['archive_sha256']
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(z) as arc:
            assert all(n.startswith('PROBE-0031/') and '..' not in Path(n).parts for n in arc.namelist())
            arc.extractall(tmp)
        res=subprocess.check_output([sys.executable,'post-score/replay.py',Path(tmp)/'audit'],cwd=Path(tmp)/'PROBE-0031')
        assert res.strip().endswith(b'ALL HOLD')
        print('T620 original archive, score and rehearsal passed')

if __name__=='__main__': verify()
