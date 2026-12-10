"""Build B228-complete.zip from a repository root with all five originals."""
import csv
import hashlib
from pathlib import Path
import subprocess
import zipfile

folder = Path('campaign/releases')
manifest = folder / 'B228.csv'
target = folder / 'B228-complete.zip'
payload = {'README.md':b"""# B228 study collection

This download includes five unmodified study archives, the allocation manifest, a cumulative evidence snapshot, the theory checkpoint and an offline verifier. Links in the documents use paths in the full repository at https://github.com/prabhatg/no-time-physics.

Extract into a clean directory. From that directory run the commands below with Python 3.12, NumPy 2.3.5, Git, Lean 4.14.0, Z3 4.13.3, a POSIX shell, coreutils and diff on PATH. Leave Python assertions enabled.

```sh
sha256sum -c SHA256SUMS
python campaign/releases/verify_collection_B228.py
```

The verifier checks each archive against the B228 manifest, then extracts each into a temporary directory. T603 reruns the registered scorer on the original inputs and compares the complete output byte for byte. The result remains incomplete, with one of five comparisons scoreable. T604, G650, T605 and G651 run their own replay scripts including scoped histories and formal checks. T603's separate rehearsal and figure generation are outside this collection check. A successful replay establishes reproducibility only.
"""}
def sha(b):
    return hashlib.sha256(b).hexdigest()
for path in [manifest, folder/'verify_collection_B228.py',
             Path('docs/theory-after-B228.md'), Path('docs/evidence_B228.md')]:
    payload[str(path)] = path.read_bytes()
with manifest.open(newline='') as f:
    rows = list(csv.DictReader(f))
assert len(rows)==5
for row in rows:
    path = Path(row['archive'])
    data = path.read_bytes() if path.is_file() else subprocess.check_output(
        ['git','--no-lazy-fetch','show','HEAD:'+str(path)])
    assert sha(data)==row['archive_sha256'],path
    payload[str(path)] = data
payload['SHA256SUMS'] = ''.join(f'{sha(payload[p])}  {p}\n' for p in sorted(payload)).encode()
with zipfile.ZipFile(target,'w') as z:
    for name, data in sorted(payload.items()):
        info = zipfile.ZipInfo(name, date_time=(2026,12,10,0,0,0))
        info.create_system=3
        info.external_attr=0o100644<<16
        z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
sidecar = target.with_suffix('.sha256')
sidecar.write_text(f'{sha(target.read_bytes())}  {target}\n')
print(sidecar.read_text().strip(),target.stat().st_size,'bytes')
