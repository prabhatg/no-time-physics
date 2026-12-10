"""Build the deterministic B229 collection through T608 from the repository root."""
import csv
import hashlib
import io
from pathlib import Path
import subprocess
import zipfile

release = Path('campaign/releases')
peer = Path('campaign/agent-a/peer/PROBE-0025')
target = release/'B229-A.zip'
manifest = release/'B229.csv'
readme = """# B229 through T608

Three studies are included. Two places are still open in this group at the checkpoint. The original archives keep their published names and byte contents. The evidence and theory pages link to paths in the full repository at https://github.com/prabhatg/no-time-physics.

Extract this collection into a new directory. From that directory run the following commands on Linux x86-64 with Python 3.12, NumPy 2.3.5, Git, OpenSSL, a POSIX shell, coreutils, diff, Lean 4.14.0 and Z3 4.13.3 on PATH. Keep Python assertions enabled.

```sh
sha256sum -c SHA256SUMS
python campaign/releases/verify_collection_B229_A.py
```

The offline verifier checks all three ZIP digests, runs the independent Agent A recount on the T606 commissioning and revealed held records, and runs the T607 and T608 replays in fresh directories. T606-exact.json is a separate receipt for the original full T606 verification, including its coverage study. The offline recount reads the held event ledger directly. It does not regenerate the T606 random streams.

Reproducibility includes negative results. T607 preserves the failed assumption that calibration always transfers. T608 retains all 30 wrong recovery forecasts, alongside the signed error estimates.
"""
def sha(data):
    return hashlib.sha256(data).hexdigest()
files = {'README.md':readme.encode()}
for p in (release/'verify_collection_B229_A.py', release/'T606-exact.json',
          Path('docs/evidence_B229-T608.md'), Path('docs/theory-B229-T608.md'),
          peer/'recount.py', peer/'recount.txt', peer/'commission.py', peer/'verify_public.py'):
    files[str(p)] = p.read_bytes()
raw = manifest.read_bytes()
lines = raw.splitlines(keepends=True)
rows = list(csv.DictReader(io.StringIO(raw.decode(),newline='')))[:3]
assert [(r['canonical_id'],r['lane_id']) for r in rows] == [
    ('T606','PROBE-0025'), ('T607','LAW-0044'), ('T608','LAW-0045')]
reader = csv.reader(io.StringIO(raw.decode(),newline=''))
for i in range(4):
    next(reader)
files[str(manifest)]=b''.join(lines[:reader.line_num])
for row in rows:
    p=Path(row['archive'])
    content=p.read_bytes() if p.is_file() else subprocess.check_output(['git','show','HEAD:'+str(p)])
    assert sha(content)==row['archive_sha256'],p
    files[str(p)]=content
files['SHA256SUMS']=''.join(f'{sha(files[k])}  {k}\n' for k in sorted(files)).encode()
with zipfile.ZipFile(target,'w') as archive:
    for name,data in sorted(files.items()):
        info=zipfile.ZipInfo(name,(2026,12,10,0,0,0))
        info.create_system=3
        info.external_attr=0o100644<<16
        archive.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
sidecar=target.with_suffix('.sha256')
sidecar.write_text(f'{sha(target.read_bytes())}  {target}\n')
print(sidecar.read_text().strip(),target.stat().st_size,'bytes')
