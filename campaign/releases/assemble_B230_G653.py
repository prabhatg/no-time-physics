"""Build the one-study B230 snapshot. Run from the repo root."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZipInfo

release = Path('campaign/releases')
peer = Path('campaign/agent-a/peer/G653-medium')
out = release / 'B230-G653.zip'
paths = [
    Path('campaign/agent-a/archives/LAW-0047.zip'),
    Path('docs/theory-B230-G653.md'), Path('docs/evidence_B230-G653.md'),
    release / 'verify_collection_G653.py',
    *(peer / name for name in ['README.md','check.txt','review.py','stamps.csv',
                               'invariant.expected','invariant.smt2'])
]
files = {p.as_posix(): p.read_bytes() for p in paths}
manifest = (release / 'B230.csv').read_bytes().splitlines(keepends=True)
assert b'LAW-0047,G653,' in manifest[1]
files['campaign/releases/B230.csv'] = b''.join(manifest[:2])
files['README.md'] = b"""# B230 through G653

The original LAW-0047.zip includes the registered simulation, its replay and the
study-only history. The slower-medium challenge in campaign/agent-a/peer/G653-medium
was added after scoring and is excluded from the registered result.

Use Python 3.12, Git, coreutils, Lean 4.14.0 and Z3 4.13.3 in the extracted folder.

    sha256sum -c SHA256SUMS
    python campaign/releases/verify_collection_G653.py

The evidence and theory snapshots also link to earlier material in the repository
at https://github.com/prabhatg/no-time-physics. Only the new study and its checks
are included for offline replay.
"""
files['SHA256SUMS'] = ''.join(sha256(v).hexdigest()+'  '+k+'\n'
                              for k,v in sorted(files.items())).encode()
with ZipFile(out, 'w') as z:
    for name, value in sorted(files.items()):
        entry = ZipInfo(name, date_time=(2026,12,10,0,0,0))
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        z.writestr(entry,value)
checksum = sha256(out.read_bytes()).hexdigest()+'  '+str(out)+'\n'
out.with_suffix('.sha256').write_text(checksum)
print(checksum.strip())
