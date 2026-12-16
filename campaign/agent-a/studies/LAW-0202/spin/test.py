"""Independent numerical diagnostic. The two-mode polar matrix keeps the first vertex between the two modes and the contact at the soft external leg."""
import numpy as np
from numpy import eye,cos,sin,trace
s=[np.array(x) for x in [[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]]
G=np.array([np.kron(s[0],j) for j in s]+[np.kron(s[2],eye(2))])
I=eye(4,dtype=complex)
def kernel(k):
 return (sum(1-cos(k))-1)*I+1j*np.einsum('i,ijk->jk',sin(k),G)
def test(q):
 b=sum(1-cos(q))-1
 r=(b*b+sum(sin(q)**2))**.5
 W=b+1
 exact=-(3*r**3+3*r**2*W+2*r*r+18*r*W-19*r+9*W*W+9*W-18)/(4*(r+1)**2*(r+b))
 def sm(p,m,u,a):
  x=(p[u]+q[u])/2
  J=a*(1j*G[u]*cos(x)+I*sin(x))
  T=a*a/2*(I*cos(p[u])-1j*G[u]*sin(p[u]))
  A=np.block([[kernel(p)+T,J],[J,kernel(q)]])
  l,_,h=np.linalg.svd(A)
  D=eye(8)*(1+m/2)+(1-m/2)*(l@h)
  return D[:4,:4]-D[:4,4:]@np.linalg.solve(D[4:,4:],D[4:,:4])
 def coeff(p,m,u,h):
  return (sm(p,m,u,h)-sm(p,m,u,0))/h**2
 def val(h):
  o=np.zeros(4)
  d=0
  for u in range(4):
   d+=trace(coeff(o,h,u,h)-coeff(o,-h,u,h)).real/(8*h)
   for j,v in enumerate(eye(4)*h):d-=trace(G[j]@(coeff(v,0,u,h)-coeff(-v,0,u,h))).imag/(32*h)
  return d
 diff=(4*val(.001)-val(.002))/3-exact
 assert abs(diff)<1e-5
for q in [[1,2,3,1],[3,3,3,3],[.1,.2,.3,.4],[.5,.8,-1,1],[1.6,1.7,2.8,.1]]:test(np.array(q))
print("Five independent numerical polar differences agree to absolute tolerance 1e-5")
