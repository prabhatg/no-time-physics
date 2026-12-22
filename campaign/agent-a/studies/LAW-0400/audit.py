from pathlib import Path
from collections import Counter
from hashlib import sha256
import csv
from z3 import IntVal,Solver,Or,unsat
b=Path('claims.tsv').read_bytes().splitlines(True)
assert sha256(b''.join(b[:811])).hexdigest()=='ed857ad036d567b9b15a17aefcf9ef29dd71839676bc6984d9bada4bd1824f36'
def table(f):
    return list(csv.DictReader(Path(f+'.tsv').read_text().splitlines(),delimiter='\t',quoting=csv.QUOTE_NONE))
c=table('claims')
assert all(len(t)==7 and t['later_change'] for t in c)
assert {x['LAW'] for x in c}=={f'LAW-{n:04d}' for n in range(1,401)}
assert all(int(x['LAW'][-4:])>382 for x in c[810:])
for r in (c[:810],c[810:],c):
    print(len(r), sorted(Counter(x['kind'] for x in r).items()),sorted(Counter(x['status'] for x in r).items()))
r=table('milestone')
sectors={x['sector'] for x in r[-11:]}
for n in range(383,401):
    a=[x for x in r if x['study']==f'LAW-{n:04d}']
    assert len(a)==len(sectors)==11 and {x['sector'] for x in a}==sectors
for i in (198,77):
    print(i,sorted(Counter(x['classification'] for x in r[-i:]).items()))
print('screen of claims')
import re
for q in ['asymptotic safety|asymptotically safe|Shaposhnikov|Eichhorn','radial acceleration|SPARC|\\bMOND\\b','JUNO|trimaximal|TM2','Higgs|Yukawa','mixing angle|neutrino mixing']:
    print(q,sorted(set(t['LAW'] for t in c if re.search(q,' '.join(t.values()),re.I))))
s=Solver()
s.add(Or(sum(IntVal(i) for i in [2,2,1,3,5,2])!=15,IntVal(15)+5!=20,
         IntVal(len(c))!=810+62,IntVal(len(sectors))*18!=198))
assert s.check()==unsat
print('counts checked')
