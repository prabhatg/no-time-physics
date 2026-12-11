"""Build the immutable first B232 snapshot using only the first manifest record."""
import zipfile
from pathlib import Path as P
from hashlib import sha256
base=P('campaign/releases')
m=base/'B232.csv'
paths=[P('campaign/agent-a/archives/LAW-0055.zip'),base/'replay_T618.py',P('docs/evidence_B232-T618.md'),P('docs/theory-B232-T618.md')]
paths+=list(P('campaign/agent-a/reviews/T617-profile').glob('*.*'))
data={str(p):p.read_bytes() for p in paths}
data[str(m)]=b''.join(m.read_bytes().splitlines(keepends=True)[:2])
assert len(data)==8
data['README.md']=b"""# B232 open group | T618, first of five

From this folder run sha256sum -c SHA256SUMS then python campaign/releases/replay_T618.py. Tested with Linux, Python 3.12.16, Lean 4.14.0, Z3 4.13.3, Git and standard shell utilities. No network needed. Byte comparisons assume the listed versions.

The original study ZIP in campaign/agent-a/archives contains the full result, protocol, frozen tables, apparatus, raw records, formal checks, history and replay. The T617 profile check is an uncounted follow-up. For the wider record see docs/theory-B232-T618.md. Links outside the collection refer to github.com/prabhatg/no-time-physics.
"""
data['SHA256SUMS']=''.join(sha256(data[n]).hexdigest()+'  '+n+'\n' for n in sorted(data)).encode()
dest=base/'B232-T618.zip'
with zipfile.ZipFile(dest,'w') as out:
    for name in sorted(data):
        out.writestr(zipfile.ZipInfo(name,(2026,12,10,0,0,0)),data[name],compress_type=zipfile.ZIP_DEFLATED)
dest.with_suffix('.sha256').write_text(sha256(dest.read_bytes()).hexdigest()+'  '+str(dest)+'\n')
