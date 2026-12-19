import ar
from ar import np,ct,tempfile,subprocess,student,sparse
from scipy.special import expn
from scipy.integrate import quad
M=1/16
orig=ar.kernel
def massive(lib,p):
    D=orig(lib,p)
    if len(p)!=ar.N:return D
    L=sparse.tril(D,k=-1,format='csr')/ar.norm
    Lt=L.T.tocsr()
    g=M*ar.norm/np.sqrt(ar.rho)
    def solve(x,reverse):
        x=np.ascontiguousarray(x)
        y=np.empty_like(x)
        A=Lt if reverse else L
        assert A.indices.dtype==np.int32 and A.indptr.dtype==np.int32
        lib.sweep(len(p),A.indptr.ctypes.data,A.indices.ctypes.data,x.ctypes.data,y.ctypes.data,g,reverse)
        return y
    q=np.random.default_rng(335).normal(size=len(p))
    for i,A in enumerate([L,Lt]):
        r=solve(q,i)
        assert abs(r+g*(A@r)-A@q).max()<1e-9
    def mv(x):return ar.norm*(solve(x,0)-solve(x,1))
    O=sparse.linalg.LinearOperator(D.shape,matvec=mv,dtype=float)
    O.nnz=D.nnz # ar.run logs parent link count for pairing
    return O
from scipy.linalg import eigh,eigvalsh,sqrtm
from scipy.special import xlogy
norm=np.linalg.norm

def skew(X):return (X-X.T)/2
def compress(V,C,D,I):
    U=V[I]
    return U@C@U.T,skew(U@D@U.T)
def inner(A,k):
    d,V=eigh(1j*A)
    assert d[-k]>d[-k-1]+1e-10 and d[-k]>0
    return np.sqrt(2)*np.c_[V[:,-k:].real,V[:,-k:].imag]
def ent(C,A):
    d=eigvalsh(1j*A,C)[len(A)//2:]
    assert d.min()>1e-10 and d.max()<=2+1e-6
    b=(1/d-.5).clip(0)
    return (xlogy(1+b,1+b)-xlogy(b,b)).sum()

def reference_basis(A):
    d,V=eigh(1j*A)
    U=V[:,len(A)//2:]*np.sqrt(2*d[len(A)//2:])
    return np.c_[U.real,U.imag]
def audit(C,A,B,S):
    R=sqrtm(np.linalg.solve(A.T,B.T).T)
    alt=int(np.max(abs(R.imag))>1e-10)
    if alt:R=reference_basis(B)@np.linalg.inv(reference_basis(A))
    R=R.real
    res=norm(R@A@R.T-B)/norm(B)
    err=abs(ent(R@C@R.T,B)-S)
    assert max(res,err)<1e-7
    return norm(A-B)/norm(B),res,err,eigvalsh(1j*B,C)[-1],alt

def run(lib,j):
    p,h=ar.draw(j)
    D0=ar.kernel(lib,p);D=massive(lib,p)
    V0,s0,J0=ar.host(D0);V1,s1,J1=ar.host(D)
    W=np.hstack([D@B for B in np.split(V0,14,axis=1)])
    JF=skew(V0.T@W)
    rows=[]
    for c in (0,1):
        k=2*ar.cut(ar.N,c)
        U=V0[:,:k]
        X=JF[:k,:k]
        d,V=eigh(1j*X)
        CF=((V*abs(d))@V.conj().T).real/2
        hosts=[(V1[:,:k],np.diag(s1[:k]/2),J1[:k,:k]),(U,CF,X)]
        for n,r in zip(ar.counts[:-1],ar.radii[:-1]):
            I=h<r; b=ar.cut(n,c)
            C0,A0=compress(U,np.diag(s0[:k]/2),J0[:k,:k],I)
            P=inner(A0,b)
            B=skew(P.T@A0@P)
            S0=ent(P.T@C0@P,B)
            for outer,H in enumerate(hosts):
                C,A=compress(*H,I)
                for local,Q in enumerate([inner(A,b),P]):
                    Dm=skew(Q.T@A@Q)
                    Cm=Q.T@C@Q
                    S1=ent(Cm,Dm)
                    info=audit(Cm,Dm,B,S1) if local else [0.]*5
                    rows.append([j,c,n,outer,local,S0,S1,2*(S1-S0),*info])
    print('host',j,flush=True)
    return rows
def stats(a):
    old=a[(a[:,3]==0)&(a[:,4]==0)]
    for col,name in [(5,'fix-zero.dat'),(6,'fix-mass.dat')]:
        y=np.loadtxt(name);assert np.array_equal(y[:,[0,2,4]],old[:,:3])
        np.testing.assert_allclose(old[:,col],y[:,-1],rtol=2e-6,atol=3e-7)
    print('both parent spectra replicated')
    target=-(M*expn(1,M)-np.exp(-M)+1)/(24*np.pi)
    print('benchmark',target)
    ok=True
    for k in (0,1):
        subset=a[a[:,1]==k]
        for outer in (0,1):
            y=subset[(subset[:,3]==outer)&(subset[:,4]==1)]
            print('transport rule hostfreeze count drift min median max formMax entropyMax naiveViolations maxd fallback',k,outer,len(y),*np.quantile(y[:,8],[0,.5,1]),*y[:,9:11].max(0),sum(y[:,11]>2+1e-6),y[:,11].max(),int(y[:,12].sum()))
        for first in [0,3]:
            print('window',first,'rule',k)
            n=ar.counts[first:first+3]
            x=4*np.pi*np.sqrt(3*n/(2*np.pi))
            s=np.zeros((2,2,8))
            def ci(label,z):
                m=z.mean();e=student.ppf(.975,7)*z.std(ddof=1)/np.sqrt(8)
                print(label,'mean half95 %.10f %.10f'%(m,e))
                return m,e
            for i in (0,1):
                for b in (0,1):
                    y=subset[(subset[:,3]==i)&(subset[:,4]==b)&np.isin(subset[:,2],n)]
                    s[i,b]=y[:,7].reshape(8,3)@(x-x.mean())/norm(x-x.mean())**2
                    m,e=ci('hostFixed %d localFixed %d'%(i,b),s[i,b])
                    if i and b:
                        ok &= m<0 if first else abs(m-target)<=e and m+e<0
            ci('local freeze at moving host',s[0,1]-s[0,0])
            ci('outer freeze at fixed local',s[1,1]-s[0,1])
            ci('interaction',s[1,1]-s[0,1]-s[1,0]+s[0,0])
    print('joint gate',bool(ok))
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        path=tmp+'/lib.so'
        subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','ar_links.cpp','response.cpp','-o',path],check=True)
        lib=ct.CDLL(path)
        lib.links.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_int]
        lib.sweep.argtypes=[ct.c_int]+[ct.c_void_p]*4+[ct.c_double,ct.c_int]
        lib.sweep.restype=None
        rows=np.vstack([run(lib,j) for j in range(8)])
        np.savetxt('fix.dat',rows,fmt='%.12g')
        stats(np.loadtxt('fix.dat'))
