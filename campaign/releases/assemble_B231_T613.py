"""Build the first B231 snapshot from the repository root."""
import csv
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo

release = Path('campaign/releases')
out = release / 'B231-T613.zip'
manifest = release / 'B231.csv'
study = Path('campaign/agent-a/archives/LAW-0051.zip')
files = {str(path): path.read_bytes() for path in (
    study, release / 'verify_collection_T613.py',
    Path('docs/theory-B231-T613.md'), Path('docs/evidence_B231-T613.md'))}
with manifest.open(newline='') as stream:
    reader = csv.DictReader(stream)
    row = next(reader)
    assert (row['batch'], row['lane_id'], row['canonical_id']) == ('B231', 'LAW-0051', 'T613')
    assert row['archive'] == str(study)
    assert sha256(files[str(study)]).hexdigest() == row['archive_sha256']
    # Later additions to the same batch do not belong to this snapshot.
    files[str(manifest)] = b''.join(manifest.read_bytes().splitlines(True)[:reader.line_num])

files['README.md'] = b"""# B231 through T613

Can the heat released by a simulated register tell us which way it moved?
This first release in B231 contains one study. Its original LAW-0051.zip
preserves the forecast, packet simulator, scores, checks, report, figure,
plain-file revision history and replay log. The evidence and theory snapshots
link to earlier material at https://github.com/prabhatg/no-time-physics.

Extract this collection into an empty folder. With Python 3.12, a POSIX
shell, Git, coreutils, diff, Lean 4.14.0 and Z3 4.13.3, run

    sha256sum -c SHA256SUMS
    python campaign/releases/verify_collection_T613.py

The verifier extracts the study into a temporary folder, replays it and
checks the forecasts against the recorded counts. All 315 cases are
simulated. The test concerns a signed winding in the specified packet model.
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
