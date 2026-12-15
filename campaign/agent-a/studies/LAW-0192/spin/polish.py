from seek import *
import json,gzip
from scipy.linalg import solve_triangular
from shared import covers,phase
n,k,(b,d,c)=json.load(gzip.open(sys.argv[1]))
B,D=[(np.array(z[0])+1j*np.array(z[1]))/1e9 for z in (b,d)]
X,h,rows,L=data(n,k)
links=covers(get(4,n,0)[1])
def paths(f):
    return solve_triangular(np.eye(n)-links*np.exp(1j*f),np.eye(n),unit_diagonal=True)
T=paths(phase(X/1e7))/np.maximum(paths(0).real,1)
for i,(j,idx,M,F,u) in enumerate(rows):
    z=T[idx,j]
    A=M/z.conj()[:,None]
    rows[i]=j,idx,A,F,np.linalg.qr(A)[0]
    L[2*i:2*i+2]*=np.repeat(T[:,j],2)
def P(H):
    Z=H.copy()
    for i,(_,idx,M,F,u) in enumerate(rows):
        ix=np.s_[2*i:2*i+2,(idx[:,None]*2+np.arange(2)).ravel()]
        R=H[ix].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
        Z[ix]=((R@u.conj())@u.T).reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
    return Z
def split(Y,a):
    w,U=np.linalg.eigh(Y@Y.conj().T)
    s=np.sqrt(w.clip(0));v=s>a
    E=U[:,v]
    B=E*np.sqrt(s[v]-a)
    D=(np.sqrt(s[v]-a)/s[v])[:,None]*(E.conj().T@Y)
    return B,D
def pair(X,a):return [np.rint(Y*a).astype('int64').tolist() for Y in [X.real,X.imag]]
def savecert(path,B,D):
    Y=B@D
    S=10**9
    coeff=[]
    for i,(_,idx,M,T,_) in enumerate(rows):
        R=Y[2*i:2*i+2,(idx[:,None]*2+np.arange(2)).ravel()].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
        coeff.append(pair(R@np.linalg.pinv(M.T),S*S))
    with open(path,'w') as f:dump([n,k,[pair(B,S),pair(D,S),coeff]],f)
a=float(sys.argv[2])
Y=B@D
Y/=np.vdot(L,Y).real
L=P(L);normL=np.vdot(L,L).real
Z=Y.astype(np.complex64)
for t in range(int(sys.argv[4])):
    W=P(Z)
    W+=(1-np.vdot(L,W).real)/normL*L
    if t in (280,500,760,1120,1610):
        a*=.32
        Z=(W+.32*(Z-W)).astype(np.complex64)
    if t==760:Z=Z.astype(complex)
    B,D=split(2*W-Z,a)
    Y=B@D
    Z+=1.9*(Y-W)
    if t%10==0:
        gap=np.vdot(L,Y).real-(np.linalg.norm(B)**2+np.linalg.norm(D)**2)/2
        err=np.linalg.norm(Y-P(Y))*len(L)**.5
        print(t,B.shape[1],gap,err,flush=True)
        if gap>err*1.015:
            savecert(sys.argv[3],B,D)
            break
