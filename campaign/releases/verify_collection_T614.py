"""Replay two B231 study archives from the repository or the extracted collection."""
import csv
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def check_records(study):
    expected = None
    for name in ('cases', 'forecast', 'records', 'truth', 'results', 'scores'):
        table = rows(study / (name + '.csv'))
        ids = {r['id'] for r in table}
        assert len(table) == len(ids) > 0 and all(ids), name
        if expected is None:
            expected = ids
        assert ids == expected, name
    # The final table is the comparison between the forecast and the replay.
    assert all(int(r['compared']) > 0 and int(r['differences']) == 0 for r in table)
    print(len(expected), 'matching case IDs,', sum(int(r['compared']) for r in table),
          'fields compared and no discrepancies.')


def verify():
    if not __debug__:
        raise RuntimeError('Verification requires Python assertions.')
    manifest = rows(Path('campaign/releases/B231.csv'))[:2]
    pairs = [('LAW-0051', 'T613'), ('LAW-0052', 'T614')]
    for row, (lane, tag) in zip(manifest, pairs, strict=True):
        assert (row['batch'], row['lane_id'], row['canonical_id']) == ('B231', lane, tag)
        study_zip = Path('campaign/agent-a/archives') / (lane + '.zip')
        assert str(study_zip) == row['archive']
        assert sha256(study_zip.read_bytes()).hexdigest() == row['archive_sha256']
        with TemporaryDirectory() as tmp:
            study = Path(tmp) / lane
            with ZipFile(study_zip) as archive:
                names = archive.namelist()
                assert len(names) == len(set(names))
                assert all(name and not name.startswith('.') and Path(name).name == name
                           and not name.endswith(('.bundle', '.pack')) for name in names)
                assert {'revisions.csv', 'replay.sh', 'replay.log', 'SHA256SUMS'} <= set(names)
                archive.extractall(study)
            expected = (study / 'replay.log').read_bytes()
            log = check_output(['sh', 'replay.sh'], cwd=study)
            assert log == expected, lane + ' replay log differs'
            assert log.splitlines()[-1].decode() == lane + ' clean replay passed'
            print(lane, 'archive digest and full replay log match.')
            check_records(study)


if __name__ == '__main__':
    verify()
