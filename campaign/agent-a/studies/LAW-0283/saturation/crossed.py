from itertools import permutations,product
from fractions import Fraction as F
import numpy as np
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
quats=[I,1j*X,1j*Y,1j*Z]
basis=[q*s for q,s in product(quats,(1,-1))]
g=[np.block([[np.zeros((2,2)),q],[q.conj().T,np.zeros((2,2))]]) for q in quats]
def sgn(p):return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
eps=np.zeros((4,)*4,dtype=int)
for p in permutations(range(4)):eps[p]=sgn(p)
def block(a,b):return np.block([[a,I*0],[I*0,b]])
group=np.array([block(a,b) for a,b in product(basis,repeat=2)])
H=-np.einsum('ijab,alm,bmn,pnl->pij',eps,g,g,group)/2
M=np.einsum('pij,plm->ijlm',H,group)/len(group)
D=lambda A:A.conj().T
t=sum(M[i,j]@g[k]@g[i]@D(M[k,j]) for i,j,k in product(range(4),repeat=3))
print(t)
assert np.array_equal(t,-3*np.eye(4))
# Fourth mixed derivative: full real quaternion 2 by 2 Moore determinant squared.
# Interpolate each ordinary variable at ±1, ±2 (degrees at most four).
def projection(X,Y,A,B,R):
    samples=np.array(list(product([-2,-1,1,2],repeat=4)))
    weights=np.prod(np.select([samples==-2,samples==-1,samples==1,samples==2],[1,-8,8,-1]),axis=1)
    f,h,g,j=samples.T
    d=1+X*X+Y*Y
    a=1+Y*Y;b=1+X*X
    total=0
    for k,l in product(range(4),repeat=2):
        # U has nonzero component k, external Y quaternion on coordinate l.
        u=-X*Y
        M=d*A+a*f*f+b*h*h+2*u*f*h*(k==0)
        N=d*B+a*g*g+b*j*j+2*u*g*j*(k==0)
        G=np.zeros((len(samples),4),dtype=np.int64)
        G[:,l]=d*R
        G[:,0]+=a*f*g+b*h*j
        G[:,k]+=u*(f*j+(1 if k==0 else -1)*h*g)
        Q=M*N-(G**2).sum(axis=1)
        total+=sum(int(v)**2*int(w) for v,w in zip(Q,weights))
    val=F(total,16*12**4*d**2)
    assert val==d*(-4*A*B+6*R*R)+X*X*Y*Y*(2*A*B+R*R)
    return val
for X,Y in [(0,0),(1,0),(0,1),(1,1),(2,3)]:
    print('Schur',X,Y,projection(X,Y,5,6,2))
# Spectator colors. Special chirality receives one extra slot at each old b,c.
# The other chirality is a 4-cycle for coincident choices and a path otherwise.
def dimer(A,B):
    return sum((A+B if i==j else A)*(3 if i==j else 2)
               for i,j in product(range(3),repeat=2))
assert (dimer(-4,6),dimer(2,1))==(-30,51)
print('dimer',dimer(-4,6),dimer(2,1))
print('private check',F(2*(-4)*9,150**2))
# Independent witness verification. Coordinates doubled modulo eight.
from collections import Counter
from pathlib import Path
import z3 as z
old=lambda a:all(x%2==0 for x in a) and sum(a)%4==2
dist=lambda a,b:sum(((u-v+4)%8-4)**2 for u,v in zip(a,b))
from itertools import combinations
O={t for t in product(range(8),repeat=4) if old(t)}
C={t for t in product(range(8),repeat=4) if not old(t) and len(set(x%2 for x in t))==1}
a,b,c,d=[tuple(2*int(i==j) for j in range(4)) for i in range(4)]
A,B=(0,)*4,(1,)*4
def check(h,u,v,w,x):
    assert h in C and all(y in O and dist(h,y)==4 for y in [u,v,w,x])
    assert all(dist(y,t)==8 for y,t in combinations([u,v,w,x],2))
for h in (A,B):check(h,a,b,c,d)
oldcount=Counter([b,c,d,d]);centers={A,B};chords={frozenset([a,b]),frozenset([a,c])}
rays=[]
for row in Path('packing.txt').read_text().splitlines():
    h,u,v,i,j=[tuple(map(int,t)) for t in row.split()]
    check(h,u,v,i,j)
    assert h not in centers and frozenset([u,v]) not in chords
    centers.add(h);chords.add(frozenset([u,v]));oldcount.update([i,j])
    if {i,j}&{b,c}:assert {i,j}=={b,c}
    else:rays.append((i,j))
assert len(centers)==256 and oldcount==Counter({p:4 for p in O})
print('packing old, centers, fillers, dimer',len(O),len(centers),len(centers)-2,len(centers)-2-len(rays))
# Each remaining star has degree two. Each old site degree four except d with two.
# Color edges by an Euler orientation on each connected component.
adj={}
for index,(u,v) in enumerate(rays):
    for w in (u,v):adj.setdefault(w,set()).add(index)
color=Counter()
for start in sorted(adj):
    while adj[start]:
        curr=start
        while adj[curr]:
            k=min(adj[curr]);u,v=rays[k];other=v if u==curr else u
            color[curr]+=1
            adj[curr].remove(k);adj[other].remove(k)
            curr=other
        assert curr==start
assert all(color[p]==(1 if p==d else 2) for p in O-{b,c})
print('one color at d',color[d])
# Volume packing with all four outgoing positive unit vectors.
vc=Counter()
for h in C:
    if all(x%2==0 for x in h):
        leaves=[tuple((u+v)%8 for u,v in zip(h,e)) for e in (a,b,c,d)]
        check(h,*leaves);vc.update(leaves)
assert vc==Counter({p:4 for p in O})
print('volume regular',len(vc))
def query(name,*args,expect=z.unsat):
    s=z.Solver();s.add(*args)
    result=s.check();print(name,result);assert result==expect
u,r,x,y,w,n,j=z.Ints('u r x y w n j')
query('off-center top',u>=0,r>=0,x>=0,y>=0,w>=0,j>=0,
      4*u+2*r+7*x+3*y+4*w+2*j==8*n,
      4*u+2*r+4*x+2*y+2*w==8*n,x+y+w>0)
query('even V subset',u>=0,r>=0,4*u+2*r==8*n,u%2==0,r%4!=0)
query('crossed allowed',n==128,4*u+2*r==8*n,r==4*n,u==0,expect=z.sat)
query('negative tagged term',u>=0,r>=1,-60*u-30*r+51*u>=0)
query('VR state',u==1,r==1,4*u+2*r<=8,(u+r)%2==0,expect=z.sat)
