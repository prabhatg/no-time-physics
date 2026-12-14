import sys
import numpy as np
from predict import lattice

def indices(x,y):
    n=x*y
    m=2*n+x+y
    X=np.r_[0:m,m+n:2*m+n]
    Y=np.r_[m:m+n,2*m+n:3*m+n]
    b=np.arange(n)
    even=(b%x+b//x)%2==0
    groups=[np.arange(n,n+m),b[even],b[~even]]
    coords=np.r_[b%x,np.arange((y+1)*x)%x,np.arange((x+1)*y)%(x+1)]
    return X,Y,groups,coords

def construct(H,groups,p=None):
    # Same local operations on all input basis columns for inspection.
    def red(M): return M%p if p else M
    def inv(a):
        if not p: return 1/a
        if np.ndim(a)==0: return pow(int(a),-1,p)
        return np.array([pow(int(t),-1,p) for t in a])
    h=inv(128)
    half=inv(2)
    q=inv(256)
    I=np.eye(H.shape[1],dtype=H.dtype)
    make=I.copy()
    V=red(inv(64)*H)
    W=np.zeros_like(H)
    pre=np.zeros_like(H)
    for ids in groups[:2]:
        U=H[:,ids]
        b=red(q*red(U.T@red(V-W)))
        denom=red(1-red(q*q)*red((U*U).sum(axis=0)))
        d=red(-inv(denom)[:,None]*b)
        a=red(I[ids]-half*d)
        step=red(U@a)
        make[ids]=red(a+q*red(U.T@red(pre+q*step)))
        W=red(W+h*red(U@d))
        pre=red(pre+h*step)
    ids=groups[2]
    U=H[:,ids]
    make[ids]=red(I[ids]+h*red(U.T@red(pre+h*red(U@I[ids]))))
    # Inverse from the forward gate midpoint records
    X=np.zeros_like(H)
    Y=I.copy()
    collect=np.zeros_like(I)
    for layer in (0,1,2,1,0):
        ids=groups[layer]
        U=H[:,ids]
        a=h if layer==2 else q
        denom=red(1+red(a*a)*red((U*U).sum(axis=0)))
        mid=red(inv(denom)[:,None]*red(Y[ids]-a*red(U.T@X)))
        collect[ids]=red(collect[ids]+(1 if layer==2 else half)*mid)
        X=red(X+2*a*red(U@mid))
        Y[ids]=red(2*mid-Y[ids])
    return make.T,collect.T

def forecast(x,y,h):
    A,S,G,D,m,n,_=lattice(x,y,h,64)
    X,Y,groups,coords=indices(x,y)
    L=np.eye(len(A))
    R=L.copy()
    L[np.ix_(Y,Y)],R[np.ix_(Y,Y)]=construct(A[np.ix_(X,Y)],groups)
    F=32*(S-S.T)
    vals,V=np.linalg.eigh(1j*F)
    O=((V*abs(vals))@V.conj().T).real
    sel=vals< -1e-9
    d=-vals[sel]
    Q=L@(V[:,sel]*d+1j*F@V[:,sel])/(2*np.sqrt(d))
    j=R[:,2*m+n]
    out={'cost':(j@j)/2,'L':L[np.ix_(Y,Y)],'R':R[np.ix_(Y,Y)],
         'forbidden':np.linalg.norm(Q)**2/np.trace(L@O@L.T/2)}
    for k,r in enumerate([0,32,64,128]):
        T=np.linalg.matrix_power(S,r)
        state=L@(T@j)
        out.update({f'x{k}':state,f'q{k}':-G[:,m+n:2*m+n]@state[m+n:2*m+n],
                    f'c{k}':L@T@O@L.T/2,f'k{k}':L@T@F@L.T})
    return out

if __name__=='__main__':
    out={}
    for x,y in [(5,3),(6,4),(7,5)]:
        for h in range(3):
            for k,v in forecast(x,y,h).items():
                out[f'{x}{y}{h}_{k}']=v
    np.savez_compressed(sys.argv[1],**out)
