"""Deterministic order enumeration. Rows are targets. Complex transports."""
from itertools import combinations
import numpy as np
from numpy.linalg import inv,det,norm,eigvalsh
def adj(x):return x.T.conj()
def sub(X,i,j):return X[np.ix_(i,j)]
def cover(O):return O & ~(O@O)
def elim(R,S,K):
 H=[i for i in range(len(R)) if i not in K]
 B=sub(R,K,H)@inv(np.eye(len(H))-sub(R,H,H))
 Q=sub(R,K,K)+B@sub(R,H,K)
 T=np.column_stack((np.eye(len(K)),B))
 return Q,T@sub(S,K+H,K+H)@adj(T),B
def schur(J,K):
 H=[i for i in range(len(J)) if i not in K]
 return sub(J,K,K)-sub(J,K,H)@inv(sub(J,H,H))@sub(J,H,K)
def orders(n):
 E=list(combinations(range(n),2))
 for m in range(1<<len(E)):
  O=np.zeros((n,n),bool)
  for z,(i,j) in enumerate(E):O[j,i]=bool(m&(1<<z))
  if np.all(~(O@O)|O):yield O
def close(X,Y):assert norm(X-Y)<1e-9
def run(n):
 count=forest=passes=unit=trials=fills=corr=0
 for O in orders(n):
  count+=1
  L=cover(O)
  F=bool(max(L.sum(axis=0))<=1)
  forest+=F
  i,j=np.indices((n,n))
  R=L*((3+i+2*j)/17+1j*(1+i-j)/19)
  I=np.eye(n)
  G=inv(I-R)
  J=adj(I-R)@(I-R)
  allpass=True
  for k in range(1,1<<n):
   trials+=1
   K=[i for i in range(n) if k>>i&1]
   Q,S,B=elim(R,I,K)
   Z=np.eye(len(K))-Q
   close(inv(Z),sub(G,K,K))
   close(adj(Z)@inv(S)@Z,schur(J,K))
   close(det(S)*det(schur(J,K)),1)
   if norm(B)<1e-12:
    unit+=1
    close(det(S),1)
   else:assert det(S).real>1+1e-10
   badQ=norm(Q*~cover(sub(O,K,K)))>1e-9
   badS=norm(S-np.diag(S.diagonal()))>1e-9
   fills+=int(badQ);corr+=int(badS)
   allpass=allpass and not badQ and not badS
   H=[i for i in range(n) if i not in K]
   if len(H)>=2:
    A,D,_=elim(R,I,K+H[:1])
    Q2,S2,_=elim(A,D,list(range(len(K))))
    close(Q,Q2);close(S,S2)
  assert allpass==F
  passes+=int(allpass)
 print(n,count,forest,passes,trials,unit,fills,corr)
def phases():
 for w in [1,1j,-1]:
  M=np.array([[1,1],[1,w]],complex)/2
  S=np.eye(2)+M@adj(M)
  C=abs(S[0,1])**2
  print('seam',str(w),'det, squared cross, information nats',*['%.8f'%v for v in (det(S).real,C,np.log(2.25/det(S).real))])
  # earlier L†L, hidden sources, retained sinks
  L=np.zeros((4,4),complex); L[2:,:2]=2*M
  for eps in (1.,.01):
   close(schur(adj(L)@L+eps*np.eye(4),[2,3]),eps*np.eye(2))
  # Rephasing and SU(3) transport with noncommuting local frames
  U=np.diag([1j,-1j,1])
  V=np.roll(np.eye(3),1,axis=0)
  H=np.kron(M,np.eye(3))
  H[3:,3:]=w*U/2
  A=np.block([[V,U*0],[U*0,U]])
  D=np.block([[U,V*0],[V*0,V]])
  X=A@H@adj(D)
  close(np.eye(6)+X@adj(X),A@(np.eye(6)+H@adj(H))@adj(A))
  close(eigvalsh(X@adj(X)),eigvalsh(H@adj(H)))
  print('color det',round(det(np.eye(6)+X@adj(X)).real,6))
 for a in (0.,1.):
  B=np.array([[1,a],[1,0],[1,0],[1,a]])
  C=B@B.T+np.diag([2-a*a,2,2,2-a*a])
  assert np.min(eigvalsh(C))>0
  print('four readers',C[0,3],C[0,1]*C[2,3]-C[0,3]*C[2,1])
if __name__=='__main__':
 print('n orders forests all-pass subsets unit-pass subsets-with-fill subsets-with-correlated-innovations')
 for n in range(1,6):run(n)
 phases()
