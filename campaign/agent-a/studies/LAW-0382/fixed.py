"""Order-only and marked Bernoulli tests, SJ and finite spectral checks."""
from thin import *
from reduce import orders,adj,sub,schur
from itertools import product
from math import comb
from fractions import Fraction as F
def exact(C,e):
 # dimensionless G*c/r0 at pinned tips using paths, all arithmetic rational
 W0=[1,-9,16,-8]
 M=C.astype(int)@C.astype(int)
 V=[F(1)]
 for i in range(1,len(C)):
  v=F(0)
  for j in range(i):
   if C[i,j]:
    m=int(M[i,j])
    v+=V[j]*sum(comb(m,k)*e**k*(1-e)**(m-k)*W0[k] for k in range(min(m+1,4)))
  V.append(v*e)
 return V[-1]/e
def pinned(O):
 C=np.zeros((len(O)+2,len(O)+2),bool)
 C[1:-1,1:-1]=O
 C[1:,0]=True;C[-1,:-1]=True
 return C
def subsets(n):
 for s in product([0,1],repeat=n-2):
  yield [0]+[j+1 for j,x in enumerate(s) if x]+[n-1]
def full(C,rho,d=1,T=None):
 i,j,m=interval(C)
 A=np.zeros((len(C),len(C)))
 A[i,j]=8/rho*W(m,8/rho)
 if T is not None:A=np.kron(A,np.ones((d,d)))*T
 I=np.eye(len(A))
 D=4/sqrt(6)*sqrt(8)*(A-I)
 G=-rho*solve_triangular(D,I,lower=True)
 np.fill_diagonal(G,0)
 return G,D
def sj(G):
 v,U=np.linalg.eigh(1j*(G-adj(G)))
 return (U*np.maximum(0,v))@adj(U)
def fmt(*x):print(*['%.8g'%t if not isinstance(t,str) else t for t in x])
if __name__=='__main__':
 for e,p in [(F(1,4),F(1,2)),(F(2,5),F(2,5))]:
  count=positive=0
  for n in range(6):
   for O in orders(n):
    count+=1
    C=pinned(O)
    v=exact(C,e)
    mu=var=0
    for K in subsets(len(C)):
     k=len(K)-2
     P=p**k*(1-p)**(n-k)
     x=exact(sub(C,K,K),e/p)
     mu+=P*x
     var+=P*(x-v)**2
    assert mu==v and (var>0)==(n>0)
    positive+=int(var>0)
  print('e p exact means positive variance',e,p,count,positive)
 rng=np.random.default_rng(382)
 for d in (1,2):
  N=0
  for n in range(5):
   for O in orders(n):
    C=pinned(O)
    T=np.zeros((len(C)*d,)*2,complex)
    for i,j in zip(*np.where(C)):
     if d==1: U=np.exp(1j*rng.normal())
     else:
      u=rng.normal(size=4); a,b,c,f=u/np.linalg.norm(u)
      U=np.array([[a+1j*b,c+1j*f],[-c+1j*f,a-1j*b]])
      assert abs(np.linalg.det(U)-1)<1e-10
     T[i*d:i*d+d,j*d:j*d+d]=U
    G,D=full(C,32,d,T)
    mean=0
    for K in subsets(len(C)):
     J=[d*i+j for i in K for j in range(d)]
     Y,_=full(sub(C,K,K),16,d,sub(T,J,J))
     mean+=Y[-d:,:d]/2**n
     assert np.linalg.norm(-32*np.linalg.inv(schur(D,J))[-d:,:d]-G[-d:,:d])<1e-9
    assert np.linalg.norm(mean-G[-d:,:d])<1e-9
    N+=1
  print('matrix dimension, means checked',d,N)
 # Same sprinkled subset test for both groups (Monte Carlo diagnostic)
 C=diamond(96,4,rng);N=len(C)
 for d in (1,2):
  T=np.zeros((d*N,d*N),complex)
  for i,j in zip(*np.where(C)):
   if d==1:U=np.exp(1j*rng.normal())
   else:
    u=rng.normal(size=4); a,b,c,f=u/np.linalg.norm(u)
    U=np.array([[a+1j*b,c+1j*f],[-c+1j*f,a-1j*b]])
   T[i*d:i*d+d,j*d:j*d+d]=U
  G,D=full(C,96,d,T)
  K=[0]+list(1+np.flatnonzero(rng.random(N-1)<.5))
  J=[d*i+j for i in K for j in range(d)]
  Y,_=full(sub(C,K,K),48,d,sub(T,J,J))
  assert np.linalg.norm(-96*np.linalg.inv(schur(D,J))[d:,:d]-sub(G,J,J)[d:,:d])<1e-9
  fmt('single marked 4D source sample d, retained, norm change',d,len(K),np.linalg.norm(Y[d:,:d]-sub(G,J,J)[d:,:d]))
 # SJ and Gram diagnostics
 C3=np.tri(3,k=-1)/2
 fmt('2D SJ variances 3-chain vs kept pair',sj(C3)[0,0].real,sj(C3[:2,:2])[0,0].real)
 C=diamond(96,4,rng)
 G,D=full(C,96)
 J=adj(D)@D
 fmt('Tr I,J,J² on one 4D sample',len(C),np.trace(J),np.trace(J@J))
 assert np.linalg.norm(G[:,0]-kernels(C,96,4)['smeared'])<1e-10
 K=list(np.flatnonzero(rng.random(len(C))<.5))
 Y,_=full(sub(C,K,K),48)
 A=sub(sj(G),K,K)
 fmt('rebuilt 4D relative SJ difference',np.linalg.norm(sj(Y)-A)/np.linalg.norm(A))
 # Three-chain conditional test at fixed endpoints
 C=np.tri(3,k=-1,dtype=bool);G,_=full(C,32);K=[0,2]
 H,_=full(C,16);Y,_=full(sub(C,K,K),16)
 assert abs(G[2,0]-(H[2,0]+Y[1,0])/2)<1e-12
 fmt('4D SJ diagonal, conditional rebuilt mean',sj(G)[0,0].real,(sj(H)[0,0].real+sj(Y)[0,0].real)/2)
