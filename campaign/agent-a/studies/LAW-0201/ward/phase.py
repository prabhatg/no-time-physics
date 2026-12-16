from flint import arb as A,ctx
from z3 import *
from itertools import permutations
ctx.prec=160
def check(title,*expr,status=unsat):
    s=SolverFor('QF_NRA')
    s.add(*expr)
    v=s.check()
    print(title,v)
    assert v==status
x,y,z,c,m,p,a,w,r=Reals("x y z c m p a w r")
check("central mass", c*c+y*y==1,(1-c)**2+y*y!=2*(1-c))
check("aligned total charge", c==-1,m>=0,m*m>=2*(1-c),m<2)
check("binding cone",c>=-1,c<=1,a>0,4*r==a*a*(1+c)**2, Or(r<0,r>a*a))
check("opposite mass", c==-1, 4*r==a*a*(1+c)**2,r!=0)
check("split at fixed mass", c==-1, c*c==1, m==2, m*m>=2*(1-c),r==0,status=sat)
# Permuting the two tags with the same source couplings
T=(1,-1,-1,1);M=(1,1,-1,-1)
allowed=set()
for u in permutations(range(4)):
    if tuple(T[i] for i in u)!=T:continue
    masses=tuple(M[i] for i in u)
    assert sorted(zip(T,M))==sorted(zip(T,masses))
    pair=(masses[0]-masses[1])**2
    potential=1+masses[0]*masses[1]
    allowed.add((pair,potential))
print('mass floor squared, potential strength',sorted(allowed))
assert allowed=={(0,2),(4,0)}
# Relative position Dirichlet cube at side 512 pi in unit mass.
for d in [8,4]:
    k=1/(4*d*A.pi());Delta=k*k
    R=A(256)*A.pi()*k
    # linear cutoff extends in the scaled radial coordinate from R-1 to R.
    j=R-1
    tail=(-2*j).exp()*(1+2*j+2*j*j)
    loss=tail/(1-tail)
    def tick(v):return int((v*10**12).floor().unique_fmpz())
    assert loss<A('.0001')
    print('support',d,tick(loss))
    for P in [1,2,3]:
        g=(1+A(P*P)/4).sqrt()
        def gap(df):
            v=2-df
            return (A(4+P*P)).sqrt()-(v*v+P*P).sqrt()
        low=Delta*(1-loss)/(g*gap(Delta))
        hi=Delta/(g*gap(Delta*(1-loss)))
        assert A('.99')<low<hi<A('1.01')
        print('scores',d,P,tick(low),tick(hi)+1)
