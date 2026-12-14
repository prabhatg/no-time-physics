"""Logical challenge to applying the delayed T derivative after a first velocity.
This scalar is a rival to a proposed argument. It is not a cochain calculation.
"""
import sympy as s
import z3
t,X,T,T1,U,N,A,B,a,b,c,d=s.symbols('t X T T1 U N A B a b c d')
H=s.Matrix([[-549,-276,-148,111],[-276,-549,148,-111],[-148,148,-96,72],[111,-111,72,-54]])/275
Y=s.Matrix([a,b,c,d])
ell=(-31*a+31*b-32*c+24*d)/55
# X is the first velocity in X1. U is its second coefficient.
P7=-X*T**2/3
P8=18*T+Y.dot(H*Y)/2+T**2*(a+b-U/3)+(N-A*B)*ell
params=(X,T,U,N,A,B,a,b,c,d)
point={k:0 for k in params if k!=X}
v=s.Matrix([T1 if i==T else 0 for i in params])
def at(f):return f.xreplace(point)
def grad(f):return s.Matrix([f.diff(i) for i in params])
assert at(P7)==at(P8)==0
assert at(grad(P7))==s.zeros(len(params),1)
g=at(grad(P8)+s.hessian(P7,params)*v)
assert g==s.Matrix([18-2*X*T1/3 if i==T else 0 for i in params])
assert not any(g.subs(T1,27/X))
print("stationary through scalar eight at T=0 iff X*T1=27 on this slice")
# First nonzero scalar coefficient of the minimal extension with no t^9 term.
F=(t**7*P7+t**8*P8).subs(T,t*T1).subs(point).subs(T1,27/X)
assert s.expand(F)==243*t**9/X
print("minimal extension next scalar",F)
vx,vt,vc=z3.Reals('vx vt vc')
for label,condition,goal in [
    ('frozen third coefficient',vc==0,z3.unsat),
    ('delayed motion',vx==0,z3.unsat),
    ('admissible third coefficient',vx==1,z3.sat)]:
    q=z3.SolverFor('QF_NRA')
    q.add(vt**2==0,vx*vt==0,54-2*vx*vc==0,condition)
    result=q.check()
    assert result==goal
    print(label,result)
    if result==z3.sat:
        print('T1 at velocity one',q.model().eval(vc))
