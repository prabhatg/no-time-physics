"""2+1 conditional Poisson diamonds. All detector fits use the embedding."""
import numpy as np
from itertools import permutations
from scipy.linalg import block_diag
from math import pi
import tempfile,subprocess,ctypes as ct
from flint import arb,ctx
eta=np.diag([-1.,1,1])
def draw(n,rng):
    u=rng.random(n)**(1/3)
    t=(1-u)*rng.choice([-1,1],n)
    r=u*np.sqrt(rng.random(n))
    a=rng.uniform(0,2*pi,n)
    return np.stack([t,r*np.cos(a),r*np.sin(a)],1)[np.argsort(t)]
def stencils(p):
    out=[];m=[]
    for j in range(3):
        a=j*2*pi/3
        x=p-.42*np.array([0.,np.cos(a),np.sin(a)])
        z=(x[:,1:]**2).sum(1)/.21**2
        I=(z<1)&(abs(x[:,0])<.125)
        w=np.exp(-z[I]-(x[I,0]/.125)**2)
        R=np.c_[x[I],np.ones(I.sum())]
        assert np.linalg.matrix_rank(R)==4
        L=np.linalg.pinv(R*w[:,None])*w
        assert abs(L@R-np.eye(4)).max()<1e-11
        A=np.zeros((3,len(p)));A[:,I]=L[:3]
        out.append(A);m.append(I.sum())
    return np.concatenate(out),m
def evaluate(p,lib,probe=False):
    n=len(p);L,m=stencils(p)
    t,x,y=p.T
    s=(x[:,None]-x)**2+(y[:,None]-y)**2-(t[:,None]-t)**2
    C=np.tril(s<0,-1).astype(np.uint8)
    d=np.zeros((n,n),dtype=np.int16)
    lib.lengths(n,C.ctypes.data,d.ctypes.data)
    assert np.array_equal(d>1,C)
    # independent longest length for the full order
    R=np.zeros(n,int)
    for j,row in enumerate(C):R[j]=1+max(R[row!=0],default=0)
    assert max(R)==d.max()
    rho=n/(2*pi/3)
    # Finite nuisance scale m3=2 cancels in all normalized ratios.
    g=2*(pi*rho/12)**(1/3)/(2*pi)
    G=g*C/d.clip(1);D=G-G.T
    e,Q=np.linalg.eigh(D.T@D)
    W=L@Q
    S=(W*np.sqrt(e.clip(0)))@W.T/2
    terms=[]
    for k in range(3):
        i=3*k;j=3*((k+1)%3)
        A=L[i:i+3];B=L[j:j+3]
        u=np.any(A!=0,0);v=np.any(B!=0,0)
        sq=s[u][:,v]
        assert sq.min()>0 and abs(A@D@B.T).max()<1e-10
        ref=A[:,u]@(1/(4*pi*np.sqrt(sq)))@B[:,v].T
        terms.append([eta@ref,eta@S[i:i+3,j:j+3]])
    if probe:
        from shots import budget
        # One fixed order at a time, disjoint packets, corrected quadratic product.
        J=L@D@L.T
        local=[slice(3*i,3*i+3) for i in range(3)]
        correction=[np.trace(eta@J[i,i]@eta@J[i,i])/2 for i in local]
        cov=[[S[i,j] for j in local] for i in local]
        z,v,_=budget(None,None,[eta]*3,True,(cov,correction))
        assert np.isclose(z,8*statistic_point(np.array(terms)[:,1]))
        assert v>0
        print('fixed order sign, signal, SD, N5',np.sign(z),z,np.sqrt(v),25*v/z**2)
    return np.array(terms).transpose(1,0,2,3),m
def statistic(A):
    # A is an ensemble of clockwise mixed-index derivative matrices.
    n=len(A)
    def paired(x,y):return 2*np.einsum('eij,eij,i,j->e',x,y,eta.diagonal(),eta.diagonal())
    def triple(x,y,z):return 8*np.trace(x[0]@y[1]@z[2])
    p=np.mean([paired(a,a) for a in A],0)
    T=np.mean([triple(a,a,a) for a in A])
    q=np.mean([paired(A[i],A[j]) for i,j in permutations(range(n),2)],0)
    U=np.mean([triple(A[i],A[j],A[k]) for i,j,k in permutations(range(n),3)])
    avg=A.mean(0)
    def pack(P,t):
        # A signless sentinel and explicit validity bit preserve undefined ratios.
        valid=int(min(P)>0)
        return [*P,t,valid,t/np.sqrt(P.prod()) if valid else 0]
    return np.array([pack(p,T),pack(q,U),pack(paired(avg,avg),triple(avg,avg,avg))])
def report(A):
    base=statistic(A)
    jk=np.array([statistic(np.delete(A,j,axis=0)) for j in range(len(A))])
    for i,name in enumerate(['within','cross','meanfield']):
        y=base[i];v=jk[:,i]
        print(name,'pairs C3 valid ratio',*y,'SE C3',v[:,3].std()*np.sqrt(len(A)-1))
        if y[4] and min(v[:,4]):print('ratio SE',v[:,5].std()*np.sqrt(len(A)-1))
    print('mean packet signs',sum(statistic_point(a)>0 for a in A))
def statistic_point(a):return np.trace(a[0]@a[1]@a[2])
if __name__=='__main__':
    ctx.prec=160
    target=arb(33)/(arb(12)**3).sqrt()
    assert target>arb('.79385') and target<arb('.79386')
    print('point magnitude',target.str(20))
    rng=np.random.default_rng(33006)
    with tempfile.TemporaryDirectory() as root:
        path=root+'/longest.so'
        subprocess.run(['g++','-O3','-std=c++17','-fPIC','-shared','longest.cpp','-o',path],check=True)
        lib=ct.CDLL(path)
        lib.lengths.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
        lib.lengths.restype=None
        for n in (1500,3000):
            A,M=zip(*(evaluate(draw(n,rng),lib,n==3000) for i in range(8)))
            np.savetxt('sprinkle%d.dat'%n,np.c_[M,np.array(A).reshape(8,-1)],fmt='%.15g')
            print(n,'window counts min mean max',np.min(M),np.mean(M),np.max(M))
            for name,B in zip(['continuum','SJ'],np.stack(A,axis=1)):
                print(name);report(B)
            print('done',n,flush=True)
