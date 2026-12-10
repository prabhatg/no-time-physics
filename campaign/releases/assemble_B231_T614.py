"""Build the two-study B231 snapshot from the repository root."""
import csv
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo

if not __debug__:
    raise RuntimeError('Assembly requires Python assertions.')
release = Path('campaign/releases')
out = release / 'B231-T614.zip'
manifest = release / 'B231.csv'
files = {str(path): path.read_bytes() for path in (
    release / 'verify_collection_T614.py',
    Path('docs/theory-B231-T614.md'), Path('docs/evidence_B231-T614.md'))}
with manifest.open(newline='') as stream:
    reader = csv.DictReader(stream)
    for lane, tag in [('LAW-0051', 'T613'), ('LAW-0052', 'T614')]:
        row = next(reader)
        assert (row['batch'], row['lane_id'], row['canonical_id']) == ('B231', lane, tag)
        study = Path('campaign/agent-a/archives') / (lane + '.zip')
        assert row['archive'] == str(study)
        data = study.read_bytes()
        assert sha256(data).hexdigest() == row['archive_sha256']
        files[str(study)] = data
    # Later additions to this group do not belong to this snapshot.
    files[str(manifest)] = b''.join(manifest.read_bytes().splitlines(True)[:reader.line_num])

files['README.md'] = b"""# B231 through T614

T613 asks whether heat determines the direction of a clock step.
T614 tests whether a third clock can distinguish two ways the first
pair can synchronize. Both studies use simulations.

Each original archive in campaign/agent-a/archives contains its own
README, protocol, predictions, data, code, figure, plain-file revision
history and replay log. The evidence and theory snapshots link to
earlier material at https://github.com/prabhatg/no-time-physics.

Extract this collection into an empty folder. With Python 3.12, a POSIX
shell, Git, coreutils, diff, Lean 4.14.0 and Z3 4.13.3, run

    sha256sum -c SHA256SUMS
    python campaign/releases/verify_collection_T614.py

The verifier checks the study digests, extracts both archives into
temporary folders, checks the case identifiers and forecast scores,
and compares each replay with its original log.
"""
files['SHA256SUMS'] = ''.join(
    f'{sha256(data).hexdigest()}  {name}\n' for name, data in sorted(files.items())
).encode()
with ZipFile(out, 'w') as archive:
    for name, data in sorted(files.items()):
        # Fixed archive metadata makes reruns byte reproducible.
        entry = ZipInfo(name, date_time=(2026, 12, 10, 0, 0, 0))
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, data)
checksum = f'{sha256(out.read_bytes()).hexdigest()}  {out}\n'
out.with_suffix('.sha256').write_text(checksum)
print(checksum.strip())
