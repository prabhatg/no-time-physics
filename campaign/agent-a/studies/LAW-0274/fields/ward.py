"""Cartesian potential gradient and the two scalar Noether torques."""
import sympy as s
import numpy as np
from full import gradval
u,a,b,p,x,y=s.symbols('u a b p x y', real=True)
q=[u,a,b,p,x,y]
S=(u+b+s.I*(a+p))/2
T=(u-b+s.I*(p-a))/2
X=(x+s.I*y)/s.sqrt(2)
J=4*S*T
sq=lambda z:z*s.conjugate(z)
V=(sq(1-J**2)+64*sq(X)*sq(J)*(sq(S)+sq(T)))/32
# Check derivative implementation as executed, without copying its algebra.
G=gradval(np.asarray(q,dtype=object),True)
H,U=gradval(np.asarray(q,dtype=object))
assert s.expand(H+U-V)==0
for v,w in zip(q,G):
    assert s.expand(s.diff(V,v)-s.nsimplify(w,rational=True))==0
assert s.expand(-a*G[0]+u*G[1]-p*G[2]+b*G[3])==0
assert s.expand(-y*G[4]+x*G[5])==0
print('Squared potential, six gradient components and both infinitesimal phase torques match')
