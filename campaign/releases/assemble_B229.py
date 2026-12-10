"""Assemble the five original B229 archives from the repository root."""
import csv
import hashlib
import io
from pathlib import Path
import subprocess
import zipfile

release = Path('campaign/releases')
peer = Path('campaign/agent-a/peer')
target = release/'B229-complete.zip'
manifest = release/'B229.csv'
readme = """# B229 · Five original studies

The original study ZIPs are unchanged. [Theory and next test](docs/theory-B229-T609.md) and [evidence](docs/evidence_B229-T609.md) contain links to the [full repository](https://github.com/prabhatg/no-time-physics). The [manifest](campaign/releases/B229.csv) records the owner, registration, archive path and SHA-256 of each study.

Extract into a new directory and run from that directory on Linux x86-64 with Python 3.12, NumPy 2.3.5, Git, OpenSSL, a POSIX shell, coreutils, diff, Lean 4.14.0 and Z3 4.13.3 on PATH. Keep Python assertions enabled.

```sh
sha256sum -c SHA256SUMS
python campaign/releases/verify_collection_B229.py
```

The offline verifier checks all five original archive digests and runs the studies in fresh directories.

* T606 recounts the commissioning and held histories directly. T606-exact.json contains the receipt for the earlier full replay including the coverage study. The offline recount uses the retained histories without regenerating the random streams.
* T607 and T608 replay the reference and reporting interventions. Thirty recovery predictions in T608 must still fail.
* G652 reruns the registered radar transfer score and separately checks the joint score and source sensitivities. The original four of six outliers stay in the record.
* T609 replays the crossed detector simulation, including the rival that reads source tags. The 320 comparisons concern one simulation.
"""

def sha(data):
    return hashlib.sha256(data).hexdigest()

raw = manifest.read_bytes()
rows = list(csv.DictReader(io.StringIO(raw.decode(), newline='')))
expected = [('T606','PROBE-0025'), ('T607','LAW-0044'), ('T608','LAW-0045'),
            ('G652','PROBE-0026'), ('T609','LAW-0046')]
if [(r['canonical_id'],r['lane_id']) for r in rows] != expected:
    raise ValueError('B229 study order or count')

files = {'README.md':readme.encode(), str(manifest):raw}
for p in (release/'verify_collection_B229.py', release/'T606-exact.json',
          Path('docs/evidence_B229-T609.md'), Path('docs/theory-B229-T609.md'),
          *(peer/'PROBE-0025'/f for f in ('recount.py','recount.txt','commission.py','verify_public.py')),
          *(peer/'PROBE-0026'/f for f in ('check.py','check.txt','README.md','verified.json'))):
    files[str(p)] = p.read_bytes()
for row in rows:
    owner = 'agent-a' if row['lane_id'].startswith('LAW-') else 'agent-b'
    p = Path('campaign')/owner/'archives'/(row['lane_id']+'.zip')
    if row['batch'] != 'B229' or str(p) != row['archive']:
        raise ValueError(row['lane_id'])
    content = p.read_bytes() if p.is_file() else subprocess.check_output(['git','show','HEAD:'+str(p)])
    if sha(content) != row['archive_sha256']:
        raise ValueError('Wrong archive digest for '+str(p))
    files[str(p)] = content
files['SHA256SUMS'] = ''.join(f'{sha(files[k])}  {k}\n' for k in sorted(files)).encode()
with zipfile.ZipFile(target,'w') as archive:
    for name,data in sorted(files.items()):
        info = zipfile.ZipInfo(name,(2026,12,10,0,0,0))
        info.create_system = 3
        info.external_attr = 0o100644<<16
        archive.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
sidecar = target.with_suffix('.sha256')
sidecar.write_text(f'{sha(target.read_bytes())}  {target}\n')
print(sidecar.read_text().strip(),target.stat().st_size,'bytes')
