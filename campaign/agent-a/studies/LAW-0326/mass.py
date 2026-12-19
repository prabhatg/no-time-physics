"""Extend LAW-0325 spectral.py without building hopping edges repeatedly."""
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
from math import pi
n=24
a=np.arange(1<<n,dtype=np.int32)
m=a[np.bitwise_count(a)==n//2];D=len(m)
ix=np.zeros(len(a),dtype=np.int32);ix[m]=np.arange(D)
V=np.zeros(D);flux=V.copy();h=np.sqrt(2)/n
I=[];K=[]
for i in range(n-1):
    b=(m>>i)&3
    flux+=(b&1)-i%2
    V+=(flux-.25*(-1)**i)**2
    sel=np.flatnonzero(b==1).astype(np.int32)
    I.append(sel);K.append(ix[m[sel]^(3<<i)])
del ix,a
T=csr_matrix((np.full(sum(map(len,I)),-.5/h),(np.concatenate(I),np.concatenate(K))),shape=(D,D))
del I,K
H=T+T.T+diags(h*V/2)
del T
e,x=eigsh(H,k=2,which='SA',tol=1e-10,ncv=22,v0=np.random.default_rng(326024).normal(size=D))
assert np.linalg.norm(H@x-x*e)<1e-6
y=(e[1]-e[0])**2-(2*np.sin(pi/(2*(n+1)))/h)**2
old=[float(l.split()[3]) for l in open('parent-mass.txt') if 'deviation' in l]
print('n D squared deviation',n,D,y,y*pi-1)
p=np.polyfit(1/np.arange(18,25,2),old[-3:]+[y],1)[1]
print('intercept relative',p,pi*p-1)
