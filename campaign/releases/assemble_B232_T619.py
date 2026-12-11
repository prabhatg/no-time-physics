"""Build the immutable second B232 snapshot from the first two records."""
import zipfile
from pathlib import Path as P
from hashlib import sha256
base=P('campaign/releases')
m=base/'B232.csv'
paths=[P("campaign/agent-a/archives/LAW-0056.zip"),P('campaign/agent-a/archives/LAW-0055.zip'),base/'replay_T619.py',P('docs/evidence_B232-T619.md'),P('docs/theory-B232-T619.md')]
paths+=list(P('campaign/agent-a/reviews/T617-profile').glob('*.*'))
paths+=list(P('campaign/agent-a/reviews/PROBE-0031').glob('*.*'))
data={str(p):p.read_bytes() for p in paths}
data[str(m)]=b''.join(m.read_bytes().splitlines(keepends=True)[:3])
assert len(data)==12
data['README.md']=b"""# B232 open group | T618 and T619, two of five

From this folder run sha256sum -c SHA256SUMS then python campaign/releases/replay_T619.py. Tested with Linux, Python 3.12.16, Lean 4.14.0, Z3 4.13.3, Git and standard shell utilities. No network needed. Byte comparisons assume the listed versions.

The two original study ZIPs contain protocols, frozen tables, finite models, results, formal checks, histories and replays. T619 reconstructs its 14,748 raw rows from code and verifies the digest. The T617 profile and PROBE-0031 arithmetic reviews are uncounted. For the wider record see docs/theory-B232-T619.md. Links outside the collection refer to github.com/prabhatg/no-time-physics.
"""
data['SHA256SUMS']=''.join(sha256(data[n]).hexdigest()+'  '+n+'\n' for n in sorted(data)).encode()
dest=base/'B232-T619.zip'
with zipfile.ZipFile(dest,'w') as out:
    for name in sorted(data):
        out.writestr(zipfile.ZipInfo(name,(2026,12,10,0,0,0)),data[name],compress_type=zipfile.ZIP_DEFLATED)
dest.with_suffix('.sha256').write_text(sha256(dest.read_bytes()).hexdigest()+'  '+str(dest)+'\n')
