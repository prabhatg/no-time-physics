"""Independent directional jet, parallel-field, and mixed principal symbol checks."""
from fractions import Fraction as F
from itertools import permutations

def det(m):
    n=len(m)
    return sum((-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:]) *
               prod(m[i][p[i]] for i in range(n)) for p in permutations(range(n)))

def prod(a):
    r=F(1)
    for t in a: r*=t
    return r

def adj_times(z,y,den=1):
    ((a,b),(c,d))=z
    adj=[[d,-b],[-c,a]]
    return [[sum(adj[i][k]*y[k][j] for k in range(2))/den
             for j in range(2)] for i in range(2)]

def sym(d,k):
    return [[d,k],[k,d]]

for p in ((1,2,4),(1,1,4),(2,2,2)):
    ranks=[]
    for i in range(3):
        j,k=[l for l in range(3) if l!=i]
        jac=[[2*p[j],2*p[k]],[1,1]]
        assert det(jac)==2*(p[j]-p[k])
        ranks.append(2 if det(jac)!=0 else 1)
    assert (min(ranks)==2)==(len(set(p))==3)
    print('pi',p,'direction ranks',*ranks)

levels=[F(0),F(1,2),F(1),F(2)]
for d in levels:
    r=d*d
    # Hamiltonian Hessians in the z and y components of (D,B).
    born=adj_times(sym(1,r),sym(1,0),1+r)
    a=(1-r*r)/(1+r)**2
    assert det(born)==a and born[0][0]+born[1][1]==1+a
    # For BI scale out sqrt(1+2r)^3 from the z Hessian and sqrt(1+2r) from y.
    bi=adj_times(sym(1+r,-r),sym(1+r,-r),(1+2*r)**2)
    assert bi==sym(1/(1+2*r),0)
    print('d',d,'Born squared speeds',1,a,'BI twice',bi[0][0])

for b in levels:
    for u in (0,1,3):
        a=1+b*b+4*u*u
        q=(1-b*b)/a
        for v in (0,1,2,3):
            # Read in (A_z,A_y,scalar). Potential and scalar perturbations have independent phases.
            y=(b*v,-b,2*u*v)
            m=[[(v*v-1)*(i==j)+y[i]*y[j] for j in range(3)] for i in range(3)]
            assert det(m)==(v*v-1)**2*a*(v*v-q)
        print('b u',b,u,'mixed squared speeds',1,1,q)
for b in levels:
    # P = S1+S2+S1*S2. At scalar time derivative and electric magnitude b.
    d=det(sym(F(1),b*b))
    print('pure mixed kinetic determinant at',b,d)
    assert d==1-b**4

print('directional jets and both principal symbol checks passed')
# Exploratory extension after electromagnetic tests. Two interacting scalar invariants.
# p_i=H_ii=1, H12=1/2, ∂t=2 and opposite ∂z=±1, S1=S2=3/2.
from math import sqrt
for v in map(F,(-2,-1,0,1,2)):
    g1,g2=2*v-1,2*v+1
    form=[[v*v-1+g1*g1,g1*g2/2],[g1*g2/2,v*v-1+g2*g2]]
    assert det(form)==21*v**4-14*v**2-F(1,4)
x1,x2=[(14+i*sqrt(217))/42 for i in (-1,1)]
assert x1<0<x2<1
print('two streams squared speeds %.9f %.9f growth factor %.9f'%(x1,x2,sqrt(-x1)))
# Exploratory test of a propagating completion. M=1, g_A=1, g_s=2, b=2, u=1.
for k2 in (F(1,100),1,3,4,100):
    trace=2*k2+1+4+4
    det2=k2*(k2+1-4)
    # Use the product for the sign and avoid cancellation in the lower root.
    upper=(trace+sqrt(trace**2-4*det2))/2
    lower=det2/upper
    print('completion k^2',k2,'omega^2 %.9f %.9f'%(lower,upper))
    assert (lower<0)==(k2<3) and upper>0
