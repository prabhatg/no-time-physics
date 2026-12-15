"""Can a free normalization rescue an entire predicted AA shape?"""
from pathlib import Path
from fractions import Fraction as Q
from z3 import Solver, Real, RealVal, sat, unsat
lines=Path('score.log').read_text().splitlines()
stars=Path('null.log').read_text().split('star ')[1:]
def scalar(x):
    return RealVal(str(x))
for i in range(2):
    k=next(j for j,line in enumerate(lines) if line.startswith('G%d0AA '%i))+1
    rows=stars[i].split('freeDiscrepancy\n')[1].splitlines()[:13]
    for j,name in enumerate(['A','B','free']):
        for lock in [True,False]:
            m=Real('normalization')
            s=Solver()
            s.add(m>=0)
            if lock:s.add(m==1)
            for t,line in enumerate(rows):
                obs,a,b=map(Q,lines[k+t].split()[1:4])
                p=Q(line.split()[2+j])
                # Conservative enlargement for roundoff of printed inputs
                e=3*max(a,b)+Q('1e-8')
                s.add(m*scalar(p-Q('1e-8'))<=scalar(obs+e),
                      m*scalar(p+Q('1e-8'))>=scalar(obs-e))
                if t in [0,1,4,12]:
                    outcome=s.check()
                    assert outcome in [sat,unsat]
                    print(i,name,'fixed' if lock else 'scaled','through',t,outcome)
                    if lock and name in ['A','B']:assert outcome==unsat
# Can one factor serve both stars? Can it also rescue all measured matrix entries?
for j,name in enumerate(['A','B','free']):
    m=Real('shared')
    s=Solver()
    s.add(m>=0)
    for channel in ['AA','AB','BB','Ares','resres']:
        if channel!='AA' and j==2:break
        for i in range(2):
            k=next(l for l,line in enumerate(lines) if line.startswith('G%d%d%s '%(i,j%2,channel)))+1
            rows=stars[i].split('freeDiscrepancy\n')[1].splitlines()[:13]
            for t,line in enumerate(rows):
                obs,a,b=map(Q,lines[k+t].split()[1:4])
                p=Q(lines[k+t].split()[-2] if j<2 else line.split()[4])
                e=3*max(a,b)+Q('1e-8')
                s.add(m*scalar(p-Q('1e-8'))<=scalar(obs+e),
                      m*scalar(p+Q('1e-8'))>=scalar(obs-e))
        check=s.check()
        assert check in [sat,unsat]
        print(name,'shared scale including',channel,check)
