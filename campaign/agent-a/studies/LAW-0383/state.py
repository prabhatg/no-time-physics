"""Exact mask sums (floating matrices), purity, phase controls and interference."""
import numpy as np
from itertools import product
from math import sqrt
def sj(G):
 H=1j*(G-G.T.conj())
 x,u=np.linalg.eigh(H)
 return (u*x.clip(min=0))@u.T.conj()
def kernel(C,e):
 return C*(1-e)**(C@C)
def lift(C,e):
 W=np.zeros_like(C,dtype=complex)
 for b in product([False,True],repeat=len(C)):
  n=sum(b);ids=np.ix_(b,b)
  W[ids]+=e**n*(1-e)**(len(C)-n)*sj(kernel(C[ids],1))/e**2
 return W
def check(C,e):
 W=lift(C,e)
 K=kernel(C,e)
 assert np.allclose(W-W.T,1j*(K-K.T)) and np.linalg.eigvalsh(W).min()>-1e-12
 Z=np.zeros_like(W)
 for b in product([False,True],repeat=len(C)):
  n=sum(b);ids=np.ix_(b,b)
  Z[ids]+=.5**len(C)*lift(C[ids],2*e)/.25
 assert np.allclose(Z,W)
 return W
C=np.tril(np.ones((3,3)),-1)
for e in [.125,.25,.5]:
 W=check(C,e)
 R=W[::2,::2].real*2/(1-e)
 v=2+e/(sqrt(2)*(1-e))
 assert np.allclose(R,[[v,2-v],[2-v,v]])
 print('chain e purity',e,round(1/sqrt(np.linalg.det(R)),8))
# Diamond with two disjoint routes. Purely path-dependent propagation and gauge transforms.
C=np.array([[0.,0,0,0],[1,0,0,0],[1,0,0,0],[1,1,1,0]])
W=check(C,.25)
for theta in [0,np.pi/2,np.pi]:
 U=kernel(C,1).astype(complex)
 U[3,1]=np.exp(1j*theta)
 g=np.diag(np.exp(1j*np.arange(4)*.21))
 V=g@U@g.conj().T
 assert np.allclose(sj(V),g@sj(U)@g.conj().T)
 print('loop phase/pi, two-hop power',theta/np.pi,round(abs((V@V)[3,0])**2,7))
K=kernel(C,.25)
for name,S in [('weighted',W),('SJ',sj(K)),('extra',W+.4*np.eye(4))]:
 f,g=np.eye(4)[3],np.eye(4)[0]
 p,m=[(z.conj()@S@z).real for z in [f+1j*g,f-1j*g]]
 assert abs(m-p-2*f@(K-K.T)@g)<1e-11
 print(name,'difference sum',round(m-p,7),round(m+p,7))
# relabel a spacelike pair
P=np.eye(4)[[0,2,1,3]]
assert np.allclose(check(P@C@P.T,.25),P@W@P.T)
from sympy import symbols,integrate,simplify
u,v=symbols('u v')
def avg(F):return integrate((v-u)**2*F/2,(u,0,v),(v,0,1))
print('volume response normH2 / pi',avg(1),avg(u*v/8),avg((u+v-1)**2/64))
a=integrate(6*u*(1-u)*(1+u)**4,(u,0,1))
print('a=1+t W amplitude',a,round(float(2/a**.5),9))
assert simplify(avg((u+v-1)**2/64)-1/23040)==0
