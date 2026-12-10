"""Build the five-study B230 snapshot. Run from the repo root."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZipInfo

release = Path('campaign/releases')
peer = Path('campaign/agent-a/peer/G653-medium')
out = release / 'B230-complete.zip'
paths = [
    Path('campaign/agent-a/archives/LAW-0047.zip'),
    Path('docs/theory-B230-T612.md'), Path('docs/evidence_B230-T612.md'),
    release / 'verify_collection_T612.py',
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
paths.extend([Path('campaign/agent-b/archives/PROBE-0027.zip'),
              Path('campaign/agent-a/archives/LAW-0050.zip')])
p4=Path('campaign/agent-a/peer/T611-transmission')
paths.extend(p4/name for name in ['README.md','check.py','expected.txt'])
p5=Path('campaign/agent-a/peer/PROBE-0027')
paths.extend(p5/name for name in ['README.md','compare.py','crosscheck.py','rehearse.py','rehearsal.csv'])
paths.extend(p5/'opening'/name for name in ['README.md','verify.py','salts.json','hashes.json',
 'numeric-check.json','calls.json','count.json','energy.json','alt-count.json','alt-energy.json'])
paths.extend(p5/'audit'/name for name in ['README.md','audit.py','diagnostic.py','diagnostic.txt',
 'paired.csv','per-reading.csv','replay.sh','result.txt','verify-alt.txt','verify.py','verify.txt'])
files = {p.as_posix(): p.read_bytes() for p in paths}
manifest = (release / 'B230.csv').read_bytes().splitlines(keepends=True)
assert b'LAW-0047,G653,' in manifest[1]
assert b'LAW-0048,G654,' in manifest[2]
assert b'LAW-0049,T611,' in manifest[3]
assert b'PROBE-0027,T610,' in manifest[4] and b'LAW-0050,T612,' in manifest[5]
assert len(manifest)==6
files['campaign/releases/B230.csv'] = b''.join(manifest[:6])
files['README.md'] = b"""# B230 through T612 and G654

The five original ZIPs are under the two agents' archives directories.
The four LAW studies include study-only Git histories. T610 includes the
opened files from the staged test and the original simulation. Its staged
commit history is linked from the study report on GitHub. The A peer folder
contains separate checks, including both the calibration rehearsal and
the independent T610 audit. The report for each study is inside its ZIP.
Only this five-study batch and the named follow-ups are included here.

Use Python 3.12, Git, coreutils, Lean 4.14.0 and Z3 4.13.3 in the extracted folder.

    sha256sum -c SHA256SUMS
    python campaign/releases/verify_collection_T612.py

The evidence and theory snapshots also link to earlier material in the repository
at https://github.com/prabhatg/no-time-physics. The replay requires no network access.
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
