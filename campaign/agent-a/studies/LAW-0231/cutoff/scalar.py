"""Flat decoupling limit. Mixed vs lower Lorentz indices follow README."""
import sympy as S
from math import pi,sqrt
d=S.diag(-1,1,1,1)
J=S.eye(4)
P=S.Matrix(4,4,lambda i,j:S.Symbol(f'p{min(i,j)}{max(i,j)}'))
U=d*P
X1=J*U.trace()-U
X2=J*(U.trace()**2-(U*U).trace())/2-U*X1
adj=(J+U).adjugate()
assert (adj-J-X1-X2-U.adjugate()).expand()==S.zeros(4)
# G_lin(ab) on h=d rho or h=grad rho grad rho. Third derivatives cancel by commuting.
def G(T):
    def entry(a,b):
        return S.expand((sum(d[i,i]*(T(i,b,i,a)+T(i,a,i,b)-T(a,b,i,i)-T(i,i,a,b)) for i in range(4))
          - d[a,b]*sum(d[i,i]*d[j,j]*(T(i,j,i,j)-T(i,i,j,j)) for i in range(4) for j in range(4)))/2)
    return d*S.Matrix(4,4,entry)
assert G(lambda a,b,i,j:d[a,b]*P[i,j])==X1
assert (G(lambda a,b,i,j:P[a,i]*P[b,j]+P[a,j]*P[b,i])+X2).expand()==S.zeros(4)
# x,y,z track scalar legs. Plane waves of energy 1/2.
x,y,z,c,b=S.symbols('x y z c b')
p=[S.Matrix(l)/2 for l in [[1,0,0,1],[1,0,0,-1],[-1,-b,0,-c]]]
mix=-sum((v*d*q*q.T for q,v in zip(p,[x,y,z])),S.zeros(4))
A=mix.adjugate().expand().applyfunc(lambda f:f.coeff(x*y*z))
assert A==S.diag(0,0,b**2/16,0)
print('adjugate, X1 and X2 shifts verified, cubic yy',A[2,2])
assert S.integrate(S.Rational(3,8)*(1-c*c)**2,(c,-1,1))==S.Rational(2,5)
s=13.1779289617
t=13.4100382829
p=(t-s)/(2*t)
for G in [3.39927,1e-12]:
    beta=sqrt(p/(1-2*p))
    N=sqrt(1.5*(1+2*beta*beta))
    L=(s*sqrt(p/(8*pi*G)))**(1/3)
    coef=beta/(64*80*pi*N**3*sqrt(3/8))
    bound=L*(.5/coef)**(1/6)
    print('G beta N L3 a2(L3) E_bound E_bound/m2',*(f'{x:.10g}' for x in (G,beta,N,L,coef,bound,bound/sqrt(t))))
