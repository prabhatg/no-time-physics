from fractions import Fraction as F
from math import factorial
from itertools import permutations,product
from collections import defaultdict

# Independently count outgoing half paths by parity.
caps=defaultdict(F)
for n in range(1,5):
    for perm in permutations(range(4),n):
        for signs in product((-1,1),repeat=n):
            x=[0]*4
            for i,s in zip(perm,signs):
                y=x.copy()
                x[i]+=s
                caps[i,tuple(min(a,b)%2 for a,b in zip(x,y))]+=F(1,54*factorial(n))
assert len(caps)==64 and max(caps.values())==F(5,27)
line=F(2,3)*(1+3*F(3,8))
coeff=2*max(caps.values())
assert line==F(17,12)
assert coeff*4*6*4*line<100
assert 256*2*coeff<190
assert F(1,200)*100==F(1,2)
assert F(400-2*190,200)==F(1,10)
assert F(1600-2*760,200)==F(2,5)
assert 2*(1+2*6*17+8*400)==6810
assert sum(F(6**n,factorial(n)) for n in range(20))>400
assert F(151,100)*F(5,2)<4
assert 2*(4*6*17+3200)==7216
assert F(3,8)**2/6-F(3,8)**4/120>F(1,50)
assert F(15,16)**9>F(1,2)
print('Incidences',len(caps),'mass',coeff,'trace cap 190, covariance cap 100')
print('Thin cost 6810, 1% denominator 40860, branch log loss 7216')
# Lift a single real link by one turn, leaving compact links unchanged.
t=F(1,8)
assert t%1==(t+1)%1 and (t*t)%1!=((t+1)*t)%1
print("One link, two lifts disagree by 1/8 turn")
# A binary phase control. Even though a query rule depends on an
# unphysical sign, the final charge is covariant, with unit modulus.
V=list(product((-1,1),repeat=6))
allg=list(product((-1,1),repeat=4))
def run(v):
    x,y,z,t,w,s=v
    if x==1 and x*y==z*t:return 4,x*y
    return 6,x*y if x*y==z*t else -w*s
def proj(v):
    p=defaultdict(F)
    for o,a,b,c in allg:
        x,y,z,t,w,s=v
        u=o*x*a,a*y,o*z*b,b*t,o*w*c,c*s
        k,val=run(u)
        assert val==o*run(v)[1]
        p[k]+=F(o*val,len(allg))
    return p
table=[proj(v) for v in V]
for v,p in zip(V,table):
    assert sum(p.values())==run(v)[1] and sum(map(abs,p.values()))==1
    assert all(p[4]==q[4] for u,q in zip(V,table) if v[:4]==u[:4])
assert sum(len(p)==2 and p[4]!=0 and p[6]!=0 for p in table)==32
print('Signed adaptive control',len(V),'inputs',len(allg),'rotations, 32 split supports')

def widths(L):
    a=[]
    j=0
    while len(a)<=L:
        b=2**j
        l=b+(b*b+(j+1)**2-1)//(j+1)**2
        a.extend(min(b+k,2*b) for k in range(l))
        j+=1
    assert a[0]==1 and all(0<=b-a<=1 for a,b in zip(a,a[1:]))
    return a[:L+1]
def transitions(w,v):
    # Count hidden coordinates exactly on equal subdivisions.
    d=defaultdict(F)
    for k in range(w*v):
        d[k//v,k//w]+=F(1,w*v)
    assert all(0<=j-i<=1 for (i,j) in d)
    return d
for L in [2,4,8,16,32,64]:
    widths0=widths(L)
    flow=defaultdict(F)
    for i,w in enumerate(widths0[:-1]):
        v=widths0[i+1] if i+1<L else w
        tr=transitions(w,v)
        for (y,u),a in tr.items():
            for (z,b),c in tr.items():
                flow[0,i,y,z]+=a*c
                if u>y:flow[1,i+1,y,z]+=a*c
                if b>z:flow[2,i+1,u,z]+=a*c
    assert flow[0,0,0,0]==1
    E=sum(t*t for t in flow.values())
    assert E<=3*sum(F(1,w*w) for w in widths0[:-1])<16
    # Sum of swept strips by prefix recurrence. Boundary tangents are pinned.
    delta=defaultdict(F)
    cur=defaultdict(F)
    count=0
    for x in range(L):
        for (i,xx,y,z),a in flow.items():
            if i and xx==x:cur[i,y,z]+=a
        for (i,y,z),a in cur.items():
            count+=1
            delta[i,x,y,z]+=a
            if x+1<L:delta[i,x+1,y,z]-=a
            delta[0,x,y,z]-=a
            delta[0,x,y+(i==1),z+(i==2)]+=a
        delta[0,x,0,0]+=1
    clean=lambda f:{k:v for k,v in f.items() if v}
    assert clean(delta)==clean(flow)
    if L>2:assert max(a for (i,x,y,z),a in flow.items() if x>=2)<=F(1,2)
    print('L',L,'tube width',widths0[-1],'edges',len(flow),'strips',count,
          'flow cost <=',1+int(E*10**6),'millionths')
# A two-circulation control on the Z/2 subgroup. A controlled sign
# has no factorization into functions of the two individual bits.
assert all((-1)**(x*y) in (-1,1) for x,y in product([0,1],repeat=2))
M=[[(-1)**(x*y) for y in (0,1)] for x in (0,1)]
assert M[0][0]*M[1][1]!=M[1][0]*M[0][1]
# An integer harmonic cancels with four edge phases.
for v in product(range(5),repeat=4):
    f=(v[0]+v[1]-v[2]-v[3])%5
    assert (f-v[0]-v[1]+v[2]+v[3])%5==0
print('Two-curl rank test, 625 integer block cancellations')
