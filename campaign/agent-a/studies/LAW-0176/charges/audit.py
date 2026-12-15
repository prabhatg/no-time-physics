from itertools import product, combinations_with_replacement
from collections import defaultdict
from math import gcd
from fractions import Fraction as F
from pathlib import Path
import z3 as z
B=18
M=[6,3,3,2,1,1]
def anomalies(v):
    q,u,d,l,e,n=v
    return [2*q+u+d,3*q+l,sum(y*m for y,m in zip(v,M)),sum(y*y*y*m for y,m in zip(v,M))]
def quotient(v):
    return all((x-t)%6==0 for x,t in zip(v,[1,2,2,3,0,0]))
def ch(q,l,r):
    return q,-q-3,-q+3,l,3-l,(-3-l if r else 0)
def moments(v):
    # integers 6Y, unnormalized charge trace. Dummy N=0 contributes nothing.
    return tuple(sum(y**i*m for y,m in zip(v,M)) for i in [2,4])
def scan(r):
    # Enumerate the eliminated cubic directly as a bounded disjunction.
    q,x,y=z.Ints('q x y')
    s=z.SolverFor('QF_LIA')
    s.set(timeout=15000)
    V=(q,-q-x,-q+x,-3*q,3*q+y,3*q-y)
    s.add(*[z.And(-B<=u,u<=B) for u in V],z.Or(q==0,x==y,x==-y))
    if not r:s.add(V[-1]==0)
    data=set()
    while True:
        check=s.check()
        if check==z.unsat:break
        assert check==z.sat, (check,s.reason_unknown())
        model=s.model()
        v=tuple(model.eval(t).as_long() for t in V)
        assert v not in data and anomalies(v)==[0]*4
        data.add(v)
        s.add(z.Or(q!=v[0],x!=v[2]+v[0],y!=v[4]-3*v[0]))
    # Independent bounded brute force using linear equations only
    other=set()
    for Q,U,E in product(range(-B,B+1),repeat=3):
        v=Q,U,-2*Q-U,-3*Q,E,6*Q-E
        if not r and v[-1]:continue
        if max(map(abs,v))<=B and not any(anomalies(v)):other.add(v)
    assert data==other
    Path('solutions%d.dat'%r).write_text(''.join(' '.join(map(str,v))+'\n' for v in sorted(data)))
    prim={v for v in data if gcd(*v)==1}
    first={v for v in prim if next(i for i in v if i)>0}
    grp={v for v in data if quotient(v)}
    yuk={v for v in data if v==ch(v[0],v[3],r)}
    print('Z3 complete N=%d raw primitive oriented quotient Yukawa both'%(r),len(data),len(prim),len(first),len(grp),len(yuk),len(grp&yuk))
    print('both',sorted(grp&yuk),'bare N mass',[v for v in sorted(grp&yuk) if not v[-1]] if r else 'NA')
    print('blocking N=%d'%r,check)
for r in [0,1]:scan(r)
def multi():
    for g in range(3,9):
        for r in range(2):
            w=(15+r)*g-44
            if (76-w)%3:continue
            h=(76-w)//3
            if h<0:continue
            for A in combinations_with_replacement(range(-2,3),g):
                vs=[ch(1,-3+6*a,r) for a in A]
                assert all(quotient(v) for v in vs)
                err=list(map(sum,zip(*(anomalies(v) for v in vs))))
                ok=not any(err)
                assert ok==(sum(A)==0 and (r==1 or sum(a**3 for a in A)==0))
                if not ok:continue
                k,j=map(sum,zip(*(moments(v) for v in vs)))
                assert k==120*g+36*(3+r)*sum(a*a for a in A)
                yield g,r,h,A,k,j
rows=list(multi())
print('multisets',len(rows))
with open('multi.dat','w') as out:
    for g,r,h,A,k,j in rows:
        print(g,r,h,k,j,*A,file=out)
for g,r,h in sorted(set(row[:3] for row in rows)):
    s=[row for row in rows if row[:3]==(g,r,h)]
    print('g N h count k2s',g,r,h,len(s),sorted(set(row[4] for row in s)))
for m in [5,6]:
    d=defaultdict(list)
    for row in rows:d[row[4:m]].append(row)
    print('through',2*(m-4),'unique keys',len(d),'ambiguous bins',sum(len(v)>1 for v in d.values()),'max multiplicity',max(map(len,d.values())))
    print('ambiguous generation',sum(len(set(r[0] for r in v))>1 for v in d.values()),
          'ambiguous N',sum(len(set(r[1] for r in v))>1 for v in d.values()))
def loss(g,r,A):
    # 2(1−cos(nπ/6)) as a pair of integer coefficients on 1 and sqrt3.
    C=[(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0)]
    L=H=0
    for a in A:
        for n,m in zip(ch(1,-3+6*a,r),M):
            v,w=C[min(n%12,-n%12)]
            L+=m*(2-v)
            H-=m*w
    return L,H
for A in [(-2,0,2),(-2,1,1)]:
    for g,r,h,sh,k,j in rows:
        if A==sh and g==3 and r==int(1 in A):
            print('rival',g,r,h,A,k,j,loss(g,r,A),'bY',F(k,54)+F(1,6))
