from itertools import product
import sympy as s
from collections import Counter
# (6Y,center charge) per component
Q=[(1,1)]*6+[(-4,-1)]*3+[(2,-1)]*3+[(-3,0)]*2+[(6,0)]
assert len(Q)==15
# Uniform twist increment = 1/3 turn divided over 4 links.
# Compensation: phase gradient -q/4 plus global conjugation by color.
for q,t in Q+[(0,0)]:
    assert (q-t)%3==0
    for i in range(4):
        assert (-3*q*((i+1)%4-i)+4*t-q)%12==0
z=(-1+s.I*s.sqrt(3))/2
C=s.diag(1,z,z.conjugate());S=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
assert (S.H*C*S-z*C).expand()==s.zeros(3)
assert (C*S*C.H-z*S).expand()==s.zeros(3)
assert (S*C.H*S.H*C-z*s.eye(3)).expand()==s.zeros(3)
print('twist increments (1/3,1/3,0), two generator commutator omega')
def dimension(ts):
    n=[1,0,0]
    for t in ts*2:n=[n[i]+n[(i-t)%3] for i in range(3)]
    return n[0]
def flux(q):return 1 if q>0 else -1
roots={}
for j in product(range(12),repeat=3):
    line=[(q,t) for q,t in Q if all(q*k%12==0 for k in j)]
    if not line:continue
    qs,ts=zip(*line)
    # Per occupied spinor triple all three colors are filled in a single spin band.
    assert sum(ts)%3==0
    co=sum(flux(q) for q,t in line if t)
    si=sum(flux(q) for q,t in line if not t)
    roots[j]=(len(line),dimension(ts),si,co,2*(si+co))
    print(*j,*roots[j])
assert len(roots)==272
for key,n in sorted(Counter(roots.values()).items()):
    print('class',n,*key)
assert sum(v[3] for v in roots.values())==-162 and sum(v[2] for v in roots.values())==162
assert sum(1 for v in roots.values() if not v[2])==56
# Full flux, apply exact translations to the uncolored contribution only.
red={}
for (x,y,z),(_,_,si,_,_) in roots.items():
    if si:red.setdefault((x%4,y%4,z),[]).append(si)
assert all(len(v)==9 and len(set(v))==1 for v in red.values())
assert sum(a[0] for a in red.values())==18
print('full flux singlet orbits',len(red),'charge per reduced line',sum(a[0] for a in red.values()))
