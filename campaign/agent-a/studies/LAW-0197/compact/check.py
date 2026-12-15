"""Independent rational and finite-flow checker, no optimizer imports."""
from fractions import Fraction as F
from math import factorial
from itertools import product, permutations
from collections import defaultdict
import sys
name='witness.txt' if len(sys.argv)==1 else sys.argv[1]
a,b,c=open(name).read().splitlines()
cases=[list(map(int,l.split())) for l in (a,b)]
assert [l[0] for l in cases]==[16,32]
# Enumerate all oriented half routes from the origin. Group its link
# crossings under coarse translations by the fine lower endpoint parity.
incidence=defaultdict(F)
for n in range(1,5):
    for p in permutations(range(4),n):
        for sign in product([-1,1],repeat=n):
            vertex=[0]*4
            for axis,d in zip(p,sign):
                start=vertex.copy()
                vertex[axis]+=d
                odd=tuple(min(x,y)%2 for x,y in zip(start,vertex))
                incidence[axis,odd]+=F(1,54*factorial(n))
assert len(incidence)==64
caps=[F(5,27),F(1,18),F(1,27),F(1,27)]
for (axis,odd),n in incidence.items():
    assert n==caps[sum(odd)-odd[axis]]
print('64 link classes, outgoing masses',*caps)
# Return majorant: p_n²≤1/(2n), since p_1=2/3 and normalized
# recurrence; 1/(2 sqrt(2)) < 3/8, sum n^-3/2 ≤ 3.
line=F(2,3)*(1+3*F(3,8))
assert 2*3*2*line*2*max(caps)<9
for M,target in cases:
    B=M//2+1
    terms=[(F(B,2)**j/factorial(j))**2 for j in range(81)]
    assert (F(B,162))**2 < F(1,2)
    assert sum(terms[j]*F(B,2*(j+1)) for j in range(80))>F(M-1,M)*(sum(terms[:80])+2*terms[80])
    h=1/(6*B+256*4*max(caps))
    v=h*h/2/(1-h*h/12)
    assert 9*v<F(1,1000)
    assert F(151,100)/(1-9*v)<2
    d=h-6*B*v-256*4*max(caps)*v/(1-9*v)
    assert F(target,10**9)<d<F(target+1,10**9)
    assert target>1714400
    # Both shifted strings at T≥2. With at most 3R³ terms,
    # normalized correlation at R=10000 is already below 10^-2.
    R=10000
    s=F(2*target*(R-1),10**9)
    assert sum(s**k/factorial(k) for k in range(60))>600*R**3
    print('M',M,'one-shell gain floor in billionths',target)
# Uniform directed flow in a cube, with absorbing face. Decompose by
# repeatedly deleting a least-weight arc along a chosen positive path.
def flow(R):
    z=(0,0,0)
    adj=defaultdict(dict)
    energy=F(0)
    for p in product(range(R),repeat=3):
        n=sum(p)
        for k,x in enumerate(p):
            q=list(p);q[k]+=1;q=tuple(q)
            adj[p][q]=F(2*(x+1),(n+1)*(n+2)*(n+3))
            energy+=2*adj[p][q]**2
    assert energy<4
    net=defaultdict(F)
    for p,A in adj.items():
        for q,t in A.items():net[p]+=t;net[q]-=t
    assert net[z]==1 and sum(t for p,t in net.items() if R in p)==-1
    assert all(t==0 or p==z or R in p for p,t in net.items())
    w=[]
    while adj[z]:
        path=[];p=z
        while max(p)<R:
            q=min(adj[p])
            path.append((p,q))
            p=q
        step=min(adj[p][q] for p,q in path)
        assert step>0
        w.append(step)
        for p,q in path:
            adj[p][q]-=step
            if not adj[p][q]:del adj[p][q]
    assert not any(adj.values()) and sum(w)==1 and len(w)<=3*R**3
    assert sum(x*x for x in w)*len(w)>=1
    print('R',R,'paths',len(w),'mean squared flow ceiling in millionths',1+int(energy*10**6))
for r in (4,8,16):flow(r)
# Hilbert compression, positivity and strict spectral cutoff.
p=list(map(F,c.split()))
assert len(p)==9 and p[-1]==1
def pos(A):
    for i in range(len(A)):
        q=A[i][i]
        assert q>0
        for j in range(i+1,len(A)):
            for k in range(i+1,len(A)):
                A[j][k]-=A[j][i]*A[i][k]/q
for s,t in [(0,1),(F(99,100),-1)]:
    pos([[F(s,i+j+1)+F(t,i+j+2) for i in range(8)] for j in range(8)])
v=[F(1)]+[F(0)]*7
seq=[]
for k in range(17):
    seq.append(sum(y/F(j+1) for j,y in enumerate(v)))
    v=[x-v[-1]*y for x,y in zip([F(0)]+v[:-1],p)]
assert seq[:-1]==[F(1,n+1) for n in range(16)]
delta=F(1,17)-seq[-1]
assert delta==sum(x*y/F(i+j+1) for i,x in enumerate(p) for j,y in enumerate(p))
assert delta>0
print('First covariance discrepancy per K, moment 16',delta)
for M,_ in cases:
    # log(M/(M-1)) in [1/M,1/(M-1)]. coarse V(1) lower
    # exceeds twice even the larger old rounded floor.
    assert F(4,3*M)>2*F(2043,10**6) and F(2,M-1)<6
    assert delta/M>F(1,10**11)
    print('M',M,'W(16,1) log separation > 10^-11')
# Bound all Gaussian quadrature tails by .99^(2R). At a finite
# shell verify the mixed and uniform models have disjoint readings.
R=1024
bound=2*R*F(99,100)**(2*R)
cont=F(4*R*R,(2*R+1)*(4*R+1))
assert bound<F(1,10**5) and cont>F(499,1000)
print('D(1024)/K discrete < 10^-5, uniform > .499')
