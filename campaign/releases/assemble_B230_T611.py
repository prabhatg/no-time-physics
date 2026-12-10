"""Build the three-study B230 snapshot. Run from the repo root."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZipInfo

release = Path('campaign/releases')
peer = Path('campaign/agent-a/peer/G653-medium')
out = release / 'B230-T611.zip'
paths = [
    Path('campaign/agent-a/archives/LAW-0047.zip'),
    Path('docs/theory-B230-T611.md'), Path('docs/evidence_B230-T611.md'),
    release / 'verify_collection_T611.py',
    *(peer / name for name in ['README.md','check.txt','review.py','stamps.csv',
                               'invariant.expected','invariant.smt2'])
]
p2=Path('campaign/agent-a/peer/G654-composition')
paths.append(Path('campaign/agent-a/archives/LAW-0048.zip'))
paths.extend(p2/name for name in ['README.md','MEDIUM.md','Five.lean','five.smt2','five.expected',
                                  'medium.py','medium.expected','composition.py','composition.expected'])
paths.append(Path('campaign/agent-a/archives/LAW-0049.zip'))
p3=Path('campaign/agent-a/peer/T611-choice')
paths.extend(p3/name for name in ['README.md','check.py','expected.txt'])
files = {p.as_posix(): p.read_bytes() for p in paths}
manifest = (release / 'B230.csv').read_bytes().splitlines(keepends=True)
assert b'LAW-0047,G653,' in manifest[1]
assert b'LAW-0048,G654,' in manifest[2]
assert b'LAW-0049,T611,' in manifest[3]
files['campaign/releases/B230.csv'] = b''.join(manifest[:4])
files['README.md'] = b"""# B230 through T611 and G654

The three original ZIPs in campaign/agent-a/archives each contain the registered
simulation, its replay and its own study-only history. The calculations under
campaign/agent-a/peer are uncounted extensions outside the registered results.

Use Python 3.12, Git, coreutils, Lean 4.14.0 and Z3 4.13.3 in the extracted folder.

    sha256sum -c SHA256SUMS
    python campaign/releases/verify_collection_T611.py

The evidence and theory snapshots also link to earlier material in the repository
at https://github.com/prabhatg/no-time-physics. Only these three studies and their checks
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
