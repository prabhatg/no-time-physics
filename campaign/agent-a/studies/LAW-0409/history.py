"""Run in repository to rebuild the prior-work index, archived copy checked in replay."""
from pathlib import Path
from hashlib import sha256
import re,sys
out=Path('history.tsv')
if '--rebuild' in sys.argv:
    rows={}
    for f in ['claims','follow']:
        for line in Path('../LAW-0406/'+f+'.tsv').read_text().splitlines():
            if line.startswith('LAW-'): rows.setdefault(line[:8],[]).append(line)
    for i in (406,407,408):
        name='LAW-%04d'%i
        rows[name]=Path('../'+name+'/README.md').read_text().splitlines()
    pattern=r'neutrino|seesaw|cofactor|adjugate|μ–τ|TM1|PMNS|Dirac mass|Majorana|Takagi|Yukawa'
    with out.open('w') as fp:
        for name,t in sorted(rows.items()):
            s='\n'.join(t)
            keys=sorted(set(x.lower() for x in re.findall(pattern,s,re.I)))
            print(name,len(t),sha256(s.encode()).hexdigest(),','.join(keys) or '-',sep='\t',file=fp)
r=[t.split('\t') for t in out.read_text().splitlines()]
assert [x[0] for x in r]==['LAW-%04d'%k for k in range(1,409)]
print('indexed',len(r),'matches',sum(x[-1]!='-' for x in r))
for k,n,h,kw in r:
    if kw!='-': print(k,kw)
print('old97 fitted mass and mixing replay, no propagation')
exec(compile(Path('old97.py').read_text(),'old97.py','exec'))
