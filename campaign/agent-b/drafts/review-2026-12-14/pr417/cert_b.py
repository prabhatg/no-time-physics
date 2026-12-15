"""Agent B independent check of LAW-0191's sharp threshold at N=1024:
primal K=68 (a contraction exists) and dual K=67 (none exists).
Uses A's sampler for the history only. Order, supports, affine identities,
operator norm and nuclear norm are recomputed here by different methods:
exact integer affine check, then float SVD with explicit error margins
(no LDL factorization, no factor bound)."""
import sys, json, gzip, numpy as np
W=sys.argv[1]; sys.path.insert(0,W)
from shared import get
Q=10**7; n=1024
p,_=get(4,n,0)
X=np.rint(p*Q).astype('int64').astype(object)                     # exact integers
h=round((2*np.pi/(3*n))**.25*Q)
t=X[:,0]; dt=t[None,:]-t[:,None]
d2=sum((X[None,:,c]-X[:,None,c])**2 for c in (1,2,3))
prec=(dt>0)&(dt*dt>d2)                              # my own exact integer order: prec[i,j] i before j
past=prec.sum(0)
Fre=np.array([[-Q,h,0,0,h],[0,0,h,0,0],[0,0,h,0,0],[-Q,h,0,0,-h]],object)
Fim=np.array([[0]*5,[0,0,0,-h,0],[0,0,0,h,0],[0]*5],object)
def Mmat(j,a): return np.column_stack([np.full(len(a),Q,object)]+[X[a,c]-X[j,c] for c in range(4)])
# primal
_,k,rows=json.load(gzip.open(W+'/case1024_68.json.gz'))
act=[j for j in range(n) if past[j]>=k]
assert [r[0] for r in rows]==act, 'active rows differ'
L=np.zeros((2*len(rows),2*n),complex)
for i,(j,a,fields) in enumerate(rows):
    a=np.array(a); assert set(a)==set(np.nonzero(prec[:,j])[0]), 'support is not the exact past'
    M=Mmat(j,a); blk=[]
    for (dd,A),F in zip(fields,(Fre,Fim)):
        A=np.array(A,object); assert (A.dot(M)==dd*F).all(), 'affine identity fails'
        blk.append(np.array([[float(x)/dd for x in r] for r in A]))
    C=blk[0]+1j*blk[1]                                # rows (out spin r, in spin c), cols events
    for r in range(2):
        for c in range(2): L[2*i+r,2*a+c]=C[2*r+c]
s=np.linalg.svd(L,compute_uv=False)
# rounding of exact rationals to double: entrywise rel err 2^-53; Frobenius bound on error
margin=np.linalg.norm(L)*2**-52+s[0]*len(s)*2**-50
print('primal K=%d active=%d ||L||=%.9f float margin %.1e  contraction: %s'%(k,len(rows),s[0],margin,s[0]+margin<1))
# dual
_,k2,(b,dmat,c)=json.load(gzip.open(W+'/dual1024_67.json.gz'))
act2=[j for j in range(n) if past[j]>=k2]
B=np.array(b[0],float)+1j*np.array(b[1],float); D=np.array(dmat[0],float)+1j*np.array(dmat[1],float)
Y=(B@D)/1e18; v=0
for i,j in enumerate(act2):
    a=np.nonzero(prec[:,j])[0]; M=Mmat(j,a); e=(a[:,None]*2+np.arange(2)).ravel()
    Ci=[np.array(x,object) for x in c[i]]
    v+=sum((Ci[0]*Fre).ravel())+sum((Ci[1]*Fim).ravel())
    blk=[np.array(Ci[q].dot(M.T),float)/1e18 for q in (0,1)]   # exact combination of affine tests
    Yb=blk[0]+1j*blk[1]
    Y[2*i:2*i+2,e]=Yb.reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
v=float(v)/1e18
nuc=np.linalg.svd(Y,compute_uv=False).sum()
print('dual K=%d active=%d forced value v=%.6f  nuclear norm of Y=%.6f  gap=%.6f  infeasible: %s'%(k2,len(act2),v,nuc,v-nuc,v>nuc*(1+1e-9)))
BD=(B@D)/1e18
print('diagnostics: nuclear(BD)=%.6f  (|B|^2+|D|^2)/2=%.6f  |Y-BD|_F=%.3e  sqrt(r)|Y-BD|_F=%.6f'%(np.linalg.svd(BD,compute_uv=False).sum(),(np.linalg.norm(B)**2+np.linalg.norm(D)**2)/2e18,np.linalg.norm(Y-BD),np.sqrt(Y.shape[0])*np.linalg.norm(Y-BD)))
