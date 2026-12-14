import sympy as s
from itertools import combinations
from flint import nmod_mat
for name,d,ref in [('bicubic',2,[1,1]),('tetra',4,[10,11,11,11])]:
 t=s.symbols('v0:'+str(d))
 volume=s.Rational(3,2)*t[0]*t[1]*(t[0]+t[1]) if d==2 else 2*sum(a*b*c for a,b,c in combinations(t,3))
 metric=-s.hessian(s.log(volume),t)/4
 at=metric.subs(dict(zip(t,ref)))
 assert all(at[:i,:i].det()>0 for i in range(1,d+1))
 u=s.Matrix(t)
 assert s.simplify((u.T*metric*u)[0])==s.Rational(3,4)
 print(name,'volume',volume,'reference metric',at,'det',at.det())
 for p in [10009,10039]:
  assert nmod_mat([[int(a.p)*pow(int(a.q),-1,p)%p for a in row] for row in at.tolist()],p).rank()==d
x,q,p,h,U,N=s.symbols('x q p h U N',nonzero=True)
V=s.symbols('volume',positive=True)
L=V*((-x**2+q**2)/(2*N)-N*U)
vx=-N*p/V;vy=N*h/V
H=s.factor((p*x+h*q-L).subs({x:vx,q:vy}))
assert s.simplify(2*V*H/N-(-p**2+h**2+2*V**2*U))==0
assert s.simplify((s.diff(L,N)).subs({x:vx,q:vy})+H/N)==0
print('Legendre and lapse',H)
