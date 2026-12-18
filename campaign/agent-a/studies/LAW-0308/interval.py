"""Verify the combinatorial steps of the all-interval phase argument.
No matrix is fitted here. Values use exact integer masks and Gaussian integers.
"""
from orders import *
from fractions import Fraction as F
# For an open interval J with m points the first possible appearance is size m+2.
for m in range(1,5):
    transitions=Counter()
    for r in multiplicity[m+1]:
        for x in children(r):
            for i in range(m+1):
                inside=[j for j in range(i+1,m+1) if (r[j]>>i)&1 and (x[-1]>>j)&1]
                if len(inside)==m:
                    assert i==0 and x[-1]==(1<<(m+1))-1
                    J=canon[m][induced(r,inside)]
                    assert r==(0,)+tuple(2*a+1 for a in J)
                    transitions[J]+=1
    assert len(transitions)==len(multiplicity[m]) and set(transitions.values())=={1}
    print('open size, isolated components',m,len(transitions))
for n in range(3,7):
    A=(0,)*n;B=A[:-1]+(1,)
    for r in [A,B]:
        assert min(sum(1 for x in r if x==0),2)==2
    assert (marks(A)[1]-marks(A)[0]-marks(B)[1]+marks(B)[0])%4==2
    print('witness parents',n,marks(A),marks(B))
# Raw incidence characters. For p=(1+i)/2, sum of weighted successor features
# for antichain and chain. Multiply each sum by 4 to avoid fractions.
for j in range(4):
    b=1j**j;c=1j**(-j)
    z=(1+1j)*b+(1-1j)*c
    u=(-2j)*c*c+4*b*c+2j*b*b
    v=(-2j)*c*c+2*b*c+2*(1+1j)*b
    assert z/2 in [1,-1] and u==4
    print('character',j,z/2,u/4,v/4)
# Explicit rank-three example outside the stationary phase family.
# Doubled child features A3, triple, upper-V, lower-fork, C3.
A=(2,0,0);B=(0,2,0);C=(0,0,2)
T=(1+1j,1-1j,0)
def lin(*terms):return tuple(sum(c*v[i] for c,v in terms) for i in range(3))
p=(1+1j)/2;q=p.conjugate()
assert all(sum(x.real**2+x.imag**2 for x in v)==4 for v in [A,B,C,T])
assert lin((q*q,C),(2*p*q,A),(p*p,C))==A
assert lin((q*q,A),(p*q,B),(p,T))==B
assert sum(z.real**2+z.imag**2 for z in lin((q,A),(p,B)))==4
print('rank three through size three, no continuation asserted')
# Exact phase packing and product control
def amp(r):
    l,k=marks(r)
    return p**l*q**k
A=(0,0);B=(0,1)
def union(r,s):return r+tuple(x<<len(r) for x in s)
for r in [A,B]:
    for s in [A,B]:
        assert amp(union(r,s))==q**4*amp(r)*amp(s)
z=amp(A)**2*amp(B).conjugate()**2
assert z.real==-0.25
print('factored joint cross',z.real)
# Common future products for every same-size pair up to three.
for n in range(1,4):
    seen=0
    for a,b in combinations(multiplicity[n],2):
        x=union(a,b);y=union(b,a)
        assert canon[2*n][x]==canon[2*n][y] and amp(x)==amp(y)!=0
        seen+=1
    print('common extensions',n,seen)
