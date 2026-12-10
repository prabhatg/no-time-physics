"""Replay LAW-0051 from the repository or the extracted B231-T613 collection."""
import csv
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def check_counts(study):
    def keyed(name):
        table = rows(study / (name + '.csv'))
        by_id = {r['id']: r for r in table}
        assert len(table) == len(by_id) == 315, name
        return by_id

    cases, forecast, records, truth = map(keyed, ('cases', 'forecast', 'records', 'truth'))
    assert cases.keys() == forecast.keys() == records.keys() == truth.keys()
    results, scores = keyed('results'), keyed('scores')
    assert cases.keys() == results.keys() == scores.keys()
    counts = Counter()
    controls = {}
    for key, observed in records.items():
        c, f, t = cases[key], forecast[key], truth[key]
        assert all(f[k] == value for k, value in observed.items())
        assert all(results[key][k] == value for k, value in f.items())
        assert scores[key]['compared'] == '21' and scores[key]['differences'] == '0'
        y = int(t['forward']) - int(t['backward'])
        assert y == int(t['y']) == int(f['y'])
        complete = bool(observed['j'])
        assert complete == (c['lost'] == 'none')
        counts['complete'] += complete
        for method, available in [('old', True), ('gross', bool(observed['b'])), ('split', complete)]:
            assert bool(f[method]) == available
            if available:
                error = y - Fraction(f[method])
                hit = abs(error) <= 3
                assert error == Fraction(f[method + '_err'])
                assert int(hit) == int(f[method + '_in'])
                counts[method, 'all'] += 1
                counts[method, 'hits'] += hit
                counts[method, 'matched'] += complete and hit
            else:
                assert f[method + '_err'] == f[method + '_in'] == ''
        if complete:
            inside = Fraction(f['lo']) <= y <= Fraction(f['hi'])
            counts['interval'] += inside
            assert inside == (c['kind'] != 'hidden_inlet')
            if all(int(c[k]) == 0 for k in ('bypass', 'parasitic', 'misroute')):
                counts['conditional'] += 1
                assert f['split_in'] == '1'
            if c['ny'] == '3000' and c['zero0'] == c['zero1'] == '0':
                controls[c['kind']] = ({k: v for k, v in observed.items() if k != 'id'}, t['work'], y)
        else:
            assert f['lo'] == f['hi'] == ''
    assert counts['complete'] == 225 and counts['interval'] == 210
    assert counts['conditional'] == 150
    for method, totals in [('old', (315, 135, 93)), ('gross', (270, 192, 159)), ('split', (225, 150, 150))]:
        assert tuple(counts[method, k] for k in ('all', 'hits', 'matched')) == totals
    assert controls['five_back'][:2] == controls['five_warm'][:2]
    assert [controls[k][2] for k in ('five_back', 'five_warm', 'one_dump', 'combined')] == [2990, 3000, 2999, 3012]
    print('315 simulations. Among 225 complete records the three methods scored 93, 159 and 150 hits.')
    print('210 interval hits. Identical readings and work accompanied 2990 or 3000 signed steps.')


def verify():
    if not __debug__:
        raise RuntimeError('Verification requires Python assertions.')
    row = rows(Path('campaign/releases/B231.csv'))[0]
    assert (row['batch'], row['lane_id'], row['canonical_id']) == ('B231', 'LAW-0051', 'T613')
    study_zip = Path('campaign/agent-a/archives/LAW-0051.zip')
    assert str(study_zip) == row['archive']
    assert sha256(study_zip.read_bytes()).hexdigest() == row['archive_sha256']
    with TemporaryDirectory() as tmp:
        study = Path(tmp) / 'registered'
        with ZipFile(study_zip) as archive:
            names = archive.namelist()
            assert not any(name.endswith((".bundle", ".pack")) or ".git/" in name for name in names)
            assert len(names) == len(set(names))
            assert all(name and name != '..' and Path(name).name == name for name in names)
            archive.extractall(study)
        log = check_output(['sh', 'replay.sh'], cwd=study, text=True)
        assert log.splitlines()[-1] == 'LAW-0051 clean replay passed'
        print(log.splitlines()[-1])
        check_counts(study)


if __name__ == '__main__':
    verify()
