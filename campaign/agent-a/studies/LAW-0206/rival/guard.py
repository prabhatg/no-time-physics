import sympy as s
from z3 import Reals,SolverFor,Or,And,unsat
x,y,z,t,d=Reals('x y z t d')
def prove(name,*args):
    sol=SolverFor('QF_NRA'); sol.add(*args)
    status=sol.check()
    print(name,status)
    assert status==unsat
for n in [1,2]:
    prove("support", t>0, t>=.25 if n==1 else True, 4*t!=1,t!=1,(4*t-1)**n*(t-1)**2<=0)
prove("split positive",d>0,d<.75,Or(1-d<=.25,1+d<=.25,1-d<=0))
prove("weights",4*x+y==4*z+t,8*x+5*y==8*z+5*t,Or(x!=z,y!=t))
Q,R,T,h=s.symbols("Q R T h")
f=lambda a:1/(T+a)
assert s.cancel(f(Q)-f(R)-(R-Q)*f(Q)*f(R))==0
assert s.cancel(f(R)-(T+Q)*f(Q)*f(R))==0
assert s.cancel(sum((1+i*h)/(Q+1+i*h) for i in (1,-1))/2-1/(Q+1)
             +h**2*Q/((1+Q)*((1+Q)**2-h*h)))==0
print("Exact D,C,H and split identities")
# Local transverse traceless vertex in four dimensions.
x,y,z,r=s.symbols('x y z r')
q=s.Matrix([x,y,z,r]); w=q.dot(q)
P=s.eye(4)*w-q*q.T
S=s.Matrix(4,4,lambda i,j:s.Symbol("S"+str(min(i,j))+str(max(i,j))))
U=P*S*P-P*s.trace(P*S)/3
assert (q.T*U).applyfunc(s.expand)==s.zeros(1,4)
assert s.expand(s.trace(U))==0
assert U.subs({x:1,y:0,z:0,r:0})!=s.zeros(4)
print("Exact conserved TT polynomial")
