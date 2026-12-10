"""Replay G653, G654, T611, T610 and T612 independently of GitHub. Run from the extracted collection root."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from subprocess import check_output
import csv, sys

def rows(p):
    with p.open() as f:
        return list(csv.DictReader(f))

def verify():
    with TemporaryDirectory() as tmp:
        study=Path(tmp)/'registered'
        row=rows(Path('campaign/releases/B230.csv'))[0]
        assert (row['lane_id'],row['canonical_id'])==('LAW-0047','G653')
        assert sha256(Path(row['archive']).read_bytes()).hexdigest()==row['archive_sha256']
        with ZipFile(row['archive']) as z:
            assert all(Path(s).name==s for s in z.namelist())
            z.extractall(study)
        log=check_output(['sh','replay.sh'],cwd=study,text=True)
        scores=rows(study/'scores.csv')
        assert len(scores)==195 and len({r['case'] for r in scores})==13
        assert all(r['status']=='pass' for r in scores)
        print(log.splitlines()[-1],len(scores),'exact checks in 13 cases')
        peer=Path('campaign/agent-a/peer/G653-medium').resolve()
        output=check_output([sys.executable,peer/'review.py'],cwd=tmp)
        assert output==(peer/'check.txt').read_bytes()
        assert (Path(tmp)/'stamps.csv').read_bytes()==(peer/'stamps.csv').read_bytes()
        stamps=rows(peer/'stamps.csv')
        assert len(stamps)==576 and all(r['medium']==r['direct'] for r in stamps)
        solver=check_output(['z3',peer/'invariant.smt2'],cwd=tmp)
        assert solver==(peer/'invariant.expected').read_bytes()
        print('Post-score medium check passed, 576 paired stamps and three solver checks.')



    with TemporaryDirectory() as tmp:
        row=rows(Path('campaign/releases/B230.csv'))[1]
        assert (row['lane_id'],row['canonical_id'])==('LAW-0048','G654')
        assert sha256(Path(row['archive']).read_bytes()).hexdigest()==row['archive_sha256']
        with ZipFile(row['archive']) as z:
            assert all(Path(s).name==s for s in z.namelist())
            z.extractall(tmp)
        log=check_output(['sh','replay.sh'],cwd=tmp,text=True)
        scores=rows(Path(tmp)/'scores.csv')
        assert len(scores)==612 and len({r['case'] for r in scores})==12
        assert all(r['status']=='pass' for r in scores)
        result=rows(Path(tmp)/'results.csv')
        assert len(result)==36
        for o in ['0','1/5','4/5']:
            a=[r for r in result if r['offset']==o]
            assert len(a)==12
            assert sum(r['gate']=='compatible' for r in a)==8
            assert sum(r['visibility_call']=='out' for r in a)==5
            assert sum(int(r['missing']) for r in a)==1
        print(log.splitlines()[-1],len(scores),'checks in 12 cases')
        d=Path('campaign/agent-a/peer/G654-composition').resolve()
        check_output(['lean','Five.lean'],cwd=d)
        for app,src,out in [('z3','five.smt2','five.expected'),
                            (sys.executable,'medium.py','medium.expected'),
                            (sys.executable,'composition.py','composition.expected')]:
            assert check_output([app,src],cwd=d)==(d/out).read_bytes()
        print('Five-setting identity, two-centre medium and phase composition checks passed.')

    with TemporaryDirectory() as tmp:
        row=rows(Path('campaign/releases/B230.csv'))[2]
        assert (row['lane_id'],row['canonical_id'])==('LAW-0049','T611')
        assert sha256(Path(row['archive']).read_bytes()).hexdigest()==row['archive_sha256']
        with ZipFile(row['archive']) as z:
            assert all(Path(s).name==s for s in z.namelist())
            z.extractall(tmp)
        log=check_output(['sh','replay.sh'],cwd=tmp,text=True)
        scores=rows(Path(tmp)/'scores.csv')
        assert len(scores)==1940 and len({r['case'] for r in scores})==20
        assert all(r['status']=='pass' for r in scores)
        assert len(rows(Path(tmp)/'ports.csv'))==1680
        print(log.splitlines()[-1],len(scores),'checks in 20 cases')
        d=Path('campaign/agent-a/peer/T611-choice').resolve()
        assert check_output([sys.executable,'check.py'],cwd=d)==(d/'expected.txt').read_bytes()
        print('Triangle, advance information, analyzer and transmission checks passed.')

    d=Path('campaign/agent-a/peer/T611-transmission').resolve()
    assert check_output([sys.executable,'check.py'],cwd=d)==(d/'expected.txt').read_bytes()
    print('Transmission follow-up passed, 233208 exact response maxima.')
    with TemporaryDirectory() as tmp:
        row=rows(Path('campaign/releases/B230.csv'))[3]
        assert (row['lane_id'],row['canonical_id'])==('PROBE-0027','T610')
        assert sha256(Path(row['archive']).read_bytes()).hexdigest()==row['archive_sha256']
        with ZipFile(row['archive']) as z:
            assert all(s.startswith('PROBE-0027/') and '..' not in Path(s).parts for s in z.namelist())
            z.extractall(tmp)
        root=Path(tmp)/'PROBE-0027'
        log=check_output([sys.executable,'-B','post-score/replay.py',str(Path(tmp)/'reissued')],cwd=root,text=True)
        assert 'ALL HOLD' in log
        peer=Path('campaign/agent-a/peer/PROBE-0027').resolve()
        log=check_output(['sh',peer/'audit/replay.sh',root],text=True)
        print('T610 original replay passed.',log.splitlines()[-1])
    with TemporaryDirectory() as tmp:
        row=rows(Path('campaign/releases/B230.csv'))[4]
        assert (row['lane_id'],row['canonical_id'])==('LAW-0050','T612')
        assert sha256(Path(row['archive']).read_bytes()).hexdigest()==row['archive_sha256']
        with ZipFile(row['archive']) as z:
            assert all(Path(s).name==s for s in z.namelist())
            z.extractall(tmp)
        log=check_output(['sh','replay.sh'],cwd=tmp,text=True)
        scores=rows(Path(tmp)/'scores.csv')
        assert len(scores)==2520 and all(r['status']=='match' for r in scores)
        result=rows(Path(tmp)/'results.csv')
        assert len(result)==168 and len({r['id'] for r in result})==168
        assert [sum(r['error']==v for r in result) for v in ('0','15','')]==[75,9,84]
        assert sum(r['blind_error']=='0' for r in result)==36
        assert sum(r['full_call']=='unique wrong' for r in result)==3
        print(log.splitlines()[-1],'75 exact, nine misses, 84 lost copies, three false unique diagnoses.')

if __name__=='__main__':
    verify()
