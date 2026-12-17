import sympy as S
from z3 import SolverFor,Reals,unsat
x,y,z,t,d=S.symbols('x y z t d')
p=(x,y,z)
r=S.sqrt(x*x+y*y+z*z)
Phi=-1/r
H=S.hessian(Phi,p)
assert S.simplify(S.trace(H))==0
B=S.diag(-2,1,1)
assert S.simplify(H.subs({x:1,y:0,z:0})-B)==S.zeros(3)
chi=S.Function('chi')(*p)
h=S.hessian(chi,p)
e2=(S.trace(h)**2-S.trace(h*h))/2
assert S.expand((-d*S.eye(3)+t*h).det()).coeff(t,2).expand()==(-d*e2).expand()
# Variational equivalence for arbitrary scalar weight f, with discarded boundary terms
f=S.Function('f')(*p)
v=S.Matrix([chi.diff(i) for i in p])
K=S.hessian(f,p)-S.eye(3)*S.trace(S.hessian(f,p))
P=(v.T*K*v)[0]/2
left=sum((f*(S.KroneckerDelta(i,j)*S.trace(h)-h[i,j])).diff(a,b) for i,a in enumerate(p) for j,b in enumerate(p))
right=-sum(P.diff(chi.diff(a)).diff(a) for a in p)
assert S.expand(left-right)==0
print('quadratic determinant, weighted variation and Newtonian tidal signature passed')
A,R,T=Reals('A R T')
s=SolverFor('QF_NRA')
s.add(A>0,R==-2*A,T==A,R*T>=0)
assert s.check()==unsat
print('same spatial sign excluded',s.check())
