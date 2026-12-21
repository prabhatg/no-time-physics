"""Exact sum over Bernoulli masks. 8-event totally ordered detector worldline."""
import numpy as np
from itertools import product
from math import comb
ell=np.sqrt(6)/4*1.05
w=np.array([108,-1292,4168,-6696,5632,-1920,0])/100
def sj(g):
 h=1j*(g-g.T)
 d,u=np.linalg.eigh(h)
 return (u*np.maximum(d,0))@u.T.conj()
def inverse(n,e):
 A=np.zeros((n,n))
 for i in range(n):
  for j in range(i):
   m=i-j-1
   A[i,j]=sum(w[k]*comb(m,k)*e**k*(1-e)**(m-k) for k in range(m+1))
 return ell/e*(np.linalg.inv(np.eye(n)-e*A)-np.eye(n))
def weighted(n,e):
 W=np.zeros((n,n),complex)
 for b in product([0,1],repeat=n):
  k=sum(b)
  if k<2:continue
  a=np.flatnonzero(b)
  W[np.ix_(a,a)]+=e**(k-2)*(1-e)**(n-k)*sj(inverse(k,1.))
 g=inverse(n,e)
 assert np.max(abs(W-W.T-1j*(g-g.T)))<1e-9
 assert np.linalg.eigvalsh(W).min()>-1e-9
 return W
def response(W,t,b,omega):
 v=b*np.exp(1j*omega*t)
 return (v.conj()@W@v).real
for n in (2,8):
 e=.5
 W=weighted(n,e)
 other=sj(inverse(n,e))
 bad=W-(1-e)*np.diag(np.diag(W))
 print('worldline',n,'weighted and unweighted minimum eigenvalues','%.8g %.8g'%(np.linalg.eigvalsh(W)[0],np.linalg.eigvalsh(bad)[0]))
 t=np.arange(n)
 b=np.ones(2) if n==2 else np.sin(np.pi*(t+1)/(n+1))**2
 for gap in [0,np.pi/2,-np.pi/2,1.1]:
  vals=[response(M,t,b,gap) for M in (W,other,bad)]
  print('gap %.6f weighted, rebuilt, diagonal changed'%gap,*['%.8f'%v for v in vals])
  if n==2 and gap==-np.pi/2:assert vals[2]<0
 print('local variance weighted, rebuilt','%.8f %.8f'%(W[0,0].real,other[0,0].real))
 if n==8:
  # first-order probability scale g=0.005, 2-arm normal design
  p,q=[.005**2*response(M,t,b,1.1) for M in (W,other)]
  N=(3+1.281552)**2*(p*(1-p)+q*(1-q))/(p-q)**2
  print('order-g^2 probabilities %.8f %.8f normal shots/arm %.3f'%(p,q,N))
