from seek import *
import json
n,k,(b,d,c)=json.load(open(sys.argv[1]))
B,D=[(np.array(z[0])+1j*np.array(z[1]))/1e9 for z in (b,d)]
X,h,rows,L=data(n,k)
def P(H):
    Z=np.zeros_like(H)
    for i,(_,idx,M,T,u) in enumerate(rows):
        ix=np.s_[2*i:2*i+2,(idx[:,None]*2+np.arange(2)).ravel()]
        R=H[ix].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
        Z[ix]=(R-(R@u)@u.T).reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
    return Z
# Minimize nuclear norm on fixed support constraints at fixed pairing.
# Douglas-Rachford for prox nuclear + affine. SVD via Gram.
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
normL=np.vdot(L,L).real
Z=Y.copy()
for t in range(500):
    W=Z-P(Z)
    W+=(1-np.vdot(L,W).real)/normL*L
    if t>=140:
        Z=W+.975*(Z-W)
        a*=.975
    B,D=split(2*W-Z,a)
    Y=B@D
    Z+=1.6*(Y-W)
    if t%10==0:
        gap=np.vdot(L,Y).real-(np.linalg.norm(B)**2+np.linalg.norm(D)**2)/2
        err=np.linalg.norm(P(Y))*len(L)**.5
        print(t,B.shape[1],gap,err,flush=True)
        if gap>err:
            savecert(sys.argv[3],B,D)
            break
