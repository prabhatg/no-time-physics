from kernel import *
from scipy.linalg import eigh,eigvals
from scipy.special import xlogy

def cut(C,d,sy):
    n=len(C)
    v,U=eigh(C,driver='evd',check_finite=False)
    if sy:
        keep=abs(v)>=np.sqrt(n)/(4*np.pi)
    else:
        k=int(.5*n**(1-1/d))
        keep=np.zeros(len(v),bool)
        for sign in (1,-1):
            a=sign*v
            keep|=(a>=max(1e-10,np.sort(a)[-k]-1e-11)) if k else False
    return v[keep],U[:,keep]
def ent(K,R,mask,d,sy):
    C=1j*(K.T-K.conj())
    v,U=cut(C,d,sy)
    B=(U*v)@U.conj().T
    space=~(R|R.T|np.eye(len(R),dtype=bool))
    leak=np.linalg.norm(B[space])/np.linalg.norm(B)
    diag=np.linalg.norm(np.diag(B))/np.linalg.norm(B)
    M=U[mask]
    W=(M*v.clip(min=0))@M.conj().T
    t,V=cut(B[np.ix_(mask,mask)],d,sy)
    W=V.conj().T@W@V
    if not len(t):return len(v),0,leak,diag,0.
    z=eigvals(W,np.diag(t))
    assert np.max(abs(z.imag))<1e-7
    z=z.real
    assert not np.any((z>1e-7)&(z<1-1e-7))
    def xlog(x):return xlogy(x,abs(x)).sum()
    S=xlog(z)+xlog(1-z)
    return len(v),len(t),leak,diag,S
def run():
 for d in D:
    for n in Ns:
        cases=[False,True] if d==2 else [False]
        for r in reps:
            P,R,h,L,A,U,w,X=data(d,n,r)
            mask=abs(P[:,0]-1)+np.linalg.norm(P[:,1:],axis=1)<(.5 if d==2 else .7)
            K=solve(A*X,1,n/volume(d))
            O=solve(A,1,n/volume(d))
            for sy in cases:
                a=ent(K,R,mask,d,sy)
                b=ent(O,R,mask,d,sy)
                if r==0:
                    g=np.exp(1j*np.arange(n)**2*.023)
                    c=ent(K*g.conj()[:,None]*g,R,mask,d,sy)
                    assert max(abs(np.array(c)-a))<1e-8
                print(d,n,r,int(sy),*['%.9g'%x for x in (*a,*b)],flush=True)
if __name__=='__main__':run()
