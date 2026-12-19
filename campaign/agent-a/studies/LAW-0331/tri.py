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
def stencils(p,right,h):
    out=[];m=[]
    for j in range(3):
        a=j*pi/2 if right else j*2*pi/3
        x=p-.42*np.array([0.,np.cos(a),np.sin(a)])
        z=(x[:,1:]**2).sum(1)/.21**2
        I=(z<1)&(abs(x[:,0])<h)
        w=np.exp(-z[I]-(x[I,0]/h)**2)
        R=np.c_[x[I],np.ones(I.sum())]
        assert np.linalg.matrix_rank(R)==4
        L=np.linalg.pinv(R*w[:,None])*w
        assert abs(L@R-np.eye(4)).max()<1e-11
        A=np.zeros((3,len(p)));A[:,I]=L[:3]
        out.append(A);m.append(I.sum())
    return np.concatenate(out),m
def evaluate(p,lib,width=1.):
    n=len(p)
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
    rho=n/(2*pi/3*width**3)
    # Finite nuisance scale m3=2 cancels in all normalized ratios.
    g=2*(pi*rho/12)**(1/3)/(2*pi)
    G=g*C/d.clip(1);D=G-G.T
    e,Q=np.linalg.eigh(D.T@D)
    return s,D,e,Q
def measure(p,raw,right,h):
    s,D,e,Q=raw
    L,m=stencils(p,right,h)
    W=L@Q
    S=(W*np.sqrt(e.clip(0)))@W.T/2
    terms=[]
    bad=0
    for k in range(3):
        i=3*k;j=3*((k+1)%3)
        A=L[i:i+3];B=L[j:j+3]
        u=np.any(A!=0,0);v=np.any(B!=0,0)
        sq=s[u][:,v]
        bad+=np.count_nonzero(sq<=0)
        if bad:continue
        assert abs(A@D@B.T).max()<1e-10
        ref=A[:,u]@(1/(4*pi*np.sqrt(sq)))@B[:,v].T
        terms.append([eta@ref,eta@S[i:i+3,j:j+3]])
    if bad:return None,m,bad
    return np.array(terms).transpose(1,0,2,3),m,bad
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


if __name__=="__main__":
    rng=np.random.default_rng(33102)
    with tempfile.TemporaryDirectory() as root:
        path=root+'/longest.so'
        subprocess.run(['g++','-O3','-std=c++17','-fPIC','-shared','longest.cpp','-o',path],check=True)
        lib=ct.CDLL(path)
        lib.lengths.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
        lib.lengths.restype=None

        ctx.prec=160
        cases={(r,h):[] for h in (.125,.08) for r in (False,True)}
        for i in range(8):
            p=draw(3000,rng)
            raw=evaluate(p,lib)
            for c in cases:cases[c].append(measure(p,raw,*c))
            del raw
        for (r,h),items in cases.items():
            A,M,bad=zip(*items)
            print('right half min counts bad',r,h,np.min(M),*bad)
            target=arb(24 if r else 33)/(arb(12)**3).sqrt()
            print('target',target.str(16))
            if max(bad):
                assert r and h==.125
                continue
            np.savetxt('tri%d%d.dat'%(int(r),int(h*1000)),np.c_[M,np.array(A).reshape(8,-1)],fmt='%.15g')
            for lab,B in zip(['continuum','SJ'],np.stack(A,axis=1)):
                print(lab);report(B)
                a=statistic(B)[0]
                print('gate',bool(a[4] and abs(a[5]-float(target))<.12))
