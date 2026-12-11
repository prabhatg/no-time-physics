"""Assemble the closed group with all five original archives and both T615 supplements."""
import csv,zipfile
from pathlib import Path as P
from hashlib import sha256
base=P('campaign/releases')
m=base/'B231.csv'
with m.open() as f:
    group=list(csv.DictReader(f))
assert len(group)==5
files=[P(r['archive']) for r in group]+[m,base/'replay_B231.py',P('docs/evidence_B231.md'),P('docs/theory-after-B231.md')]
for folder in ['ring-rule','zeeman-1915']:
    files.extend((P('campaign/agent-b/corrections')/('PROBE-0028-'+folder)).glob('*.*'))
data={str(p):p.read_bytes() for p in files}
assert len(data)==15
data['README.md']=b"""# B231 | T613 through T617

The five original ZIPs under campaign retain their original bytes. The two correction folders accompany T615. Use the six-reading primary result in the ring-rule correction. The original eight-reading result uses a different reduction. See docs/theory-after-B231.md for the revised test and docs/evidence_B231.md for the cumulative record. Links outside this collection refer to github.com/prabhatg/no-time-physics.

Extract into an empty folder. From that folder run sha256sum -c SHA256SUMS then python campaign/releases/replay_B231.py. Tested on Linux with Python 3.12.16, git, Lean 4.14.0, Z3 4.13.3, xz, standard shell utilities and no network access. Use those versions for byte comparisons.
"""
data['SHA256SUMS']=''.join(sha256(data[n]).hexdigest()+'  '+n+'\n' for n in sorted(data)).encode()
dest=base/'B231.zip'
with zipfile.ZipFile(dest,'w') as out:
    for name in sorted(data):
        out.writestr(zipfile.ZipInfo(name,(2026,12,10,0,0,0)),data[name],compress_type=zipfile.ZIP_DEFLATED)
dest.with_suffix('.sha256').write_text(sha256(dest.read_bytes()).hexdigest()+'  '+str(dest)+'\n')
