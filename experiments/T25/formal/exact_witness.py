"""Exact transfer-amplitude and potential-derivative check on the downstream witness."""
from sympy import I, Matrix, Rational as R, conjugate, im, simplify, sqrt

q=sqrt(2)
z=(-1+I)/q
E=q
v=q
def step(p):
    return Matrix([[p-E,-1],[1,0]])

def simp(x):
    return x.applyfunc(simplify)

def col(a,b):
    return Matrix([a,b])

def abs2(a):
    return simplify(a*conjugate(a))

m=step(R(1,2))*step(0)*step(0)
dm=step(R(1,2))*Matrix([[1,0],[0,0]])*step(0)
incoming=col(1,1/z)
reflected=col(1,z)
outgoing=col(z,1)
system=(m*reflected).row_join(-outgoing)
x=simp(system.inv()*(-m*incoming))
dx=simp(system.inv()*(-dm*incoming-dm*reflected*x[0]))
r,t=x
dr,dt=dx
pr,pt=abs2(r),abs2(t)
tau_r=simplify(-im(conjugate(r)*dr)/pr)
tau_t=simplify(-im(conjugate(t)*dt)/pt)
incoming_pair=incoming+r*reflected
at_center=simp(step(0)*incoming_pair)[0]
dwell=simplify(abs2(at_center)/v)
assert (pr,pt)==(R(1,9),R(8,9))
assert simplify(tau_r-(q-R(20,9)))==0
assert simplify(tau_t-(q/2-R(2,9)))==0
assert simplify(dwell-(5*q/9-R(4,9)))==0
assert simplify(pr*tau_r+pt*tau_t-dwell)==0
assert tau_r < -R(1,10) and dwell>0 and tau_t-tau_r>R(1,4)
print("R =",pr,"T =",pt,"tau_R =",tau_r,"tau_T =",tau_t,"dwell =",dwell)
