"""Build the immutable third B232 snapshot from the first three records."""
import zipfile
from pathlib import Path as P
from hashlib import sha256
base=P('campaign/releases')
m=base/'B232.csv'
paths=[P('campaign/agent-b/archives/PROBE-0031.zip'),P("campaign/agent-a/archives/LAW-0056.zip"),P('campaign/agent-a/archives/LAW-0055.zip'),base/'replay_T620.py',P('docs/evidence_B232-T620.md'),P('docs/theory-B232-T620.md')]
paths+=list(P('campaign/agent-a/reviews/T617-profile').glob('*.*'))
paths+=list(P('campaign/agent-a/reviews/PROBE-0031').glob('*.*'))
data={str(p):p.read_bytes() for p in paths}
data[str(m)]=b''.join(m.read_bytes().splitlines(keepends=True)[:4])
assert len(data)==13
data['README.md']=b"""# B232 open group | T618, T619 and T620, three of five

From this folder run sha256sum -c SHA256SUMS then python campaign/releases/replay_T620.py. Tested with Linux, Python 3.12.16, Lean 4.14.0, Z3 4.13.3, Git and standard shell utilities. No network needed. Byte comparisons assume the listed versions.

The first two original study ZIPs contain protocols, frozen tables, finite models, results, formal checks, histories and replays. T619 reconstructs its 14,748 raw rows from code and verifies the digest. T620 includes the original retrospective transcriptions, admission decisions, scores and replay. The T617 profile and PROBE-0031 arithmetic reviews are uncounted. For the wider record see docs/theory-B232-T620.md. Links outside the collection refer to github.com/prabhatg/no-time-physics.
"""
data['SHA256SUMS']=''.join(sha256(data[n]).hexdigest()+'  '+n+'\n' for n in sorted(data)).encode()
dest=base/'B232-T620.zip'
with zipfile.ZipFile(dest,'w') as out:
    for name in sorted(data):
        out.writestr(zipfile.ZipInfo(name,(2026,12,10,0,0,0)),data[name],compress_type=zipfile.ZIP_DEFLATED)
dest.with_suffix('.sha256').write_text(sha256(dest.read_bytes()).hexdigest()+'  '+str(dest)+'\n')
