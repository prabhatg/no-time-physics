"""Exploratory positive completion by density weighting, after the SJ test."""
from fixed import *
def lift(C,e):
 A=np.zeros(C.shape,complex)
 for bits in product([0,1],repeat=len(C)):
  K=np.flatnonzero(bits)
  if not len(K):continue
  Y,_=full(sub(C,K,K),8)
  A[np.ix_(K,K)]+=e**len(K)*(1-e)**(len(C)-len(K))*sj(Y)/e**2
 return A
n=0
for size in range(1,6):
 for C in orders(size):
  G,_=full(C,32)
  A=lift(C,.25)
  assert np.linalg.eigvalsh(A).min()>-1e-9
  assert np.linalg.norm(A-A.T-1j*(G-G.T))<1e-9
  B=np.zeros_like(A)
  for bits in product([0,1],repeat=size):
   K=np.flatnonzero(bits)
   if len(K):B[np.ix_(K,K)]+=lift(sub(C,K,K),.5)*.5**(size-2)
  assert np.linalg.norm(A-B)<1e-9
  n+=1
print('positive, commutator and staged masks checked',n)
C=np.tri(3,k=-1,dtype=bool)
for m in [1,2,4,8,16]:
 A=lift(C,1/m)
 fmt('rho/r0, endpoint diagonal, |endpoint cross|',m,A[0,0].real,abs(A[-1,0]))
C=np.tri(2,k=-1,dtype=bool)
A=lift(C,.25)
B=A.copy()
B[np.diag_indices(2)]*=.25
fmt('pair and unweighted diagonal rule, min eigenvalues',0,np.linalg.eigvalsh(B).min())
assert np.linalg.eigvalsh(B).min()<-.5
