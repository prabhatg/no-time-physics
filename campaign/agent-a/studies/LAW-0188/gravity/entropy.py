"""Real neutral Sorkin-Johnston field with both spectral cuts."""
import numpy as np
from scipy.linalg import eigh,eigvals,solve_triangular
from scipy.special import xlogy
from shared import get,base,D,Ns,reps
from shape import R,split,probes,distort

def adj(x):return x.conj().T
def modes(A):
    x,U=eigh(A,driver='evd',check_finite=False)
    good=x>1e-10*max(x[-1],1.)
    return x[good][::-1],U[:,good][:,::-1]
def select(d,N,pair,scheme):
    x,U=pair
    if scheme=='sy':
        k=int(np.sum(x>=np.sqrt(N)/(4*np.pi)))
    elif scheme=='full':k=len(x)
    else:k=min(len(x),int(.5*float(scheme)*N**(1-1/d)))
    # Keep whole exact multiplets if a count rule crosses one.
    while k>0 and k<len(x) and x[k-1]-x[k]<1e-10*x[0]:k+=1
    return U[:,:k]*np.sqrt(x[:k]),k
def symplectic(X):
    k=len(X)//2
    sig=np.r_[np.ones(k),-np.ones(k)]
    D=np.linalg.cholesky((X+adj(X))/2)
    nu,V=np.linalg.eigh(adj(D)@(sig[:,None]*D))
    assert np.max(abs(nu+nu[::-1]))<1e-7
    assert nu[k]>=.5-1e-7
    occ=np.maximum(0,nu[k:]-.5)
    S=np.sum(xlogy(1+occ,1+occ)-xlogy(occ,occ))
    return float(S),occ,D,V[:,k:]
def restrict(M,x,U,k,check=False,mod=False):
    # B is the inverse square-root Darboux normalization in ± eigenmodes.
    if not k:return [0.,0.,-1.,-1.,-1.]
    B=U[:,:k]/np.sqrt(x[:k])
    B=np.column_stack([B,B.conj()])
    L=adj(B)@M
    W=L@adj(L)
    sig=np.diag(np.repeat([1.,-1.],k))
    X=W-sig/2
    S,occ,D,V=symplectic(X)
    if check:
        a=eigvals(W,sig)
        assert abs(a.imag).max()<1e-6
        s2=xlogy(a.real,abs(a.real)).sum()
        assert abs(S-s2)<1e-6
    cost=fd1=fd2=-1.
    if mod and min(occ)>1e-10:
        # A unit increase in the mean occupation of the leading outer oscillator.
        F=adj(B)@np.column_stack([M[:,0],M[:,0].conj()])
        dX=F@adj(F)
        Z=adj(V)@solve_triangular(D,F,lower=True)
        dnu=(occ+.5)*np.sum(abs(Z)**2,axis=1)
        cost=np.log1p(1/occ)@dnu
        fd1,fd2=[(symplectic(X+h*dX)[0]-S)/h for h in [1e-5,1e-7]]
        assert cost>0
    return [S,min(occ),cost,fd1,fd2]
def run(d,n,P,A,schemes):
    mask=split(P)[0] < (.5 if d==2 else R)
    m=mask.sum()
    K=base(d,n,A)
    C=1j*(K.T-K)
    global_pair=modes(C)
    for scheme in schemes:
        M,j=select(d,n,global_pair,scheme)
        # Retained commutator = retained positive part minus its conjugate.
        # Leakage outside the original causal support is physical information.
        W=M@adj(M)
        C1=2j*W.imag
        leak=np.linalg.norm(C1[~(A|A.T|np.eye(n,dtype=bool))])/np.linalg.norm(C1)
        M=M[mask]
        loc=C1[np.ix_(mask,mask)]
        x,U=modes(loc)
        _,k=select(d,m,(x,U),scheme)
        WW=M@adj(M)
        residual=np.linalg.norm(WW-U@(adj(U)@WW)-U.conj()@(U.T@WW))/np.linalg.norm(WW)
        main=scheme==('sy' if d==2 else '1')
        vals=restrict(M,x,U,k,main,main)
        yield [scheme,m,j,k,m-2*len(x),residual,leak,*vals]
def rows():
    for d in D:
        for n in Ns:
            for r in reps:
                p,A=get(d,n,r)
                for name,u,v in [('flat',0.,0.)]+(probes if d==4 else []):
                    if name=='flat':P,B=p,A
                    else:P,B=distort(p,u,v)
                    schemes=['sy','2'] if d==2 else ['1','.5','1.5']
                    if name=='flat':schemes.append('full')
                    for data in run(d,n,P,B,schemes):
                        yield [d,n,r,name,*data]
def execute():
    print('d n r shape cut m outer inner null witness leak S minocc cost sec5 sec7')
    for row in rows():
        print(*row[:9],*('%.9g'%v if abs(v)>1e-11 else 0 for v in row[9:]))
if __name__=='__main__':execute()
