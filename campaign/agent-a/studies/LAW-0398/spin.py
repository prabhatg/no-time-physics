"""Energy-density improvements from interval data on exact finite J1-J2 rings.
Use single-threaded BLAS. The swap formula and Lanczos initialization follow
LAW-0397/rings.py; the interval basis, Hessian and transfers are new here.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh, eigvalsh
from scipy.special import entr, logsumexp
from scipy.optimize import brentq, root

j2=.2

# Zero magnetization contains at least one member of every SU(2) multiplet.
def ground(N):
    labels=np.arange(1<<N,dtype=np.int32)
    b=labels[np.bitwise_count(labels)==N//2]
    D=len(b)
    idx=np.empty(1<<N,dtype=np.int32)
    idx[b]=np.arange(D)
    cols=np.empty((D,1+2*N),dtype=np.int32)
    cols[:,0]=np.arange(D)
    for r in (1,2):
        for i in range(N):
            k=(i+r)%N
            flip=((b>>i)^(b>>k))&1
            cols[:,1+(r-1)*N+i]=idx[b^(flip*((1<<i)|(1<<k)))]
    val=np.empty(cols.shape)
    val[:,0]=-N*(1+j2)/4
    val[:,1:N+1]=.5
    val[:,N+1:]=j2*.5
    H=csr_matrix((val.ravel(),cols.ravel(),np.arange(0,cols.size+1,cols.shape[1])),shape=(D,D))
    H.sum_duplicates()
    H.eliminate_zeros()
    seed=np.random.default_rng(1000+N).standard_normal(D)
    E,V=eigsh(H,k=2,which='SA',tol=2e-13,ncv=24,v0=seed)
    assert E[1]-E[0]>1e-6 and np.linalg.norm(H@V[:,0]-E[0]*V[:,0])<1e-10
    psi=np.zeros(1<<N)
    psi[b]=V[:,0]
    return psi

def operators(b,N,L):
    a=np.pi/N
    f=lambda x:np.sin(a*x)*np.sin(a*(L-x))/(a*np.sin(a*L))
    # Zero extension, then take the partial trace of crossing Pauli products.
    w=np.r_[f(np.arange(L)+.5),0.,0.]
    d=w[:-1]-w[1:]
    I=np.eye(len(b))
    def B(i,r):
        flip=((b>>i)^(b>>(i+r)))&1
        p=np.searchsorted(b,b^(flip*((1<<i)|(1<<(i+r)))))
        return I[p]/2-I/4
    y=np.array([B(i,1) for i in range(L-1)])
    z=np.array([B(i,2) for i in range(L-2)])
    # i [D_{01},D_{12}] = scalar chirality. Store its real skew part.
    c=y[:-1]@y[1:]-y[1:]@y[:-1]
    ysum=lambda weights:np.einsum('i,ijk->jk',weights,y)
    zsum=lambda weights:np.einsum('i,ijk->jk',weights,z)
    weighted=ysum((w[:L-1]+w[1:L])/2)+j2*zsum(w[1:L-1])
    midpt=ysum(f(np.arange(1,L)))+j2*zsum(w[1:L-1])
    chi=np.einsum('i,ijk->jk',d[1:L-1],c)
    return np.array([weighted,ysum(d[1:L]),ysum(d[:L-1]),zsum(d[1:L-1]),chi,midpt])

class Cut:
    def __init__(self,psi,N,L):
        assert not L%2 and 2*L<=N
        self.N=N
        self.L=L
        mat=psi.reshape(-1,1<<L)
        labels=np.arange(1<<L)
        self.mom=np.zeros(6)
        self.S=0.
        gram=np.zeros((5,5))
        self.sectors=[]
        tr=0.
        for m in range(L//2+1):
            b=labels[np.bitwise_count(labels)==m]
            mult=1 if m==L//2 else 2
            ops=operators(b,N,L)
            A=mat[:,b]
            rho=A.T@A
            Y=(ops[:5]@A.T).reshape(5,-1)
            gram+=mult*Y@Y.T
            tr+=mult*np.trace(rho)
            self.S+=mult*sum(entr(np.maximum(eigvalsh(rho),0.)))
            self.mom+=mult*np.einsum('ijk,kj->i',ops,rho)
            self.sectors.append((mult,ops))
        assert abs(tr-1)<1e-10 and abs(self.mom[4])<1e-13
        gram[4,:4]=gram[:4,4]=0
        self.minvar=eigvalsh(gram-np.outer(self.mom[:5],self.mom[:5]))[0]
        assert self.minvar>1e-9

    def eval(self,x,H=False,mid=False):
        # x=(theta,theta*aL,theta*aR,theta*a2), chirality fixed at its exact optimum.
        states=[]
        eall=[]
        for mult,ops in self.sectors:
            K=x[0]*ops[5] if mid else np.einsum('i,ijk->jk',x,ops[:4])
            e,U=eigh(K,driver='evd',check_finite=False)
            eall.extend([e]*mult)
            states.append((mult,e,U,ops))
        lz=logsumexp(-np.concatenate(eall))
        cost=lz-self.S+(x[0]*self.mom[5] if mid else x@self.mom[:4])
        sigma=np.zeros(6)
        H0=np.zeros((5,5))
        for mult,e,U,ops in states:
            p=mult*np.exp(-e-lz)
            rho=(U*p)@U.T
            sigma+=np.einsum('ijk,kj->i',ops,rho)
            if H:
                # Bogoliubov-Kubo-Mori Hessian via the logarithmic mean
                gap=np.abs(e[None,:]-e[:,None])
                W=np.maximum(p[None,:],p[:,None])
                W*=np.divide(-np.expm1(-gap),gap,out=np.ones_like(W),where=gap>0)
                T=U.T@ops[:5]@U
                T=(T*np.sqrt(W)).reshape(5,-1)
                H0+=T@T.T
        gradient=self.mom-sigma
        if mid:return cost,gradient[5]
        if not H:return cost,gradient[:4]
        # Pure imaginary spin chirality is orthogonal to the four real directions.
        H0[4,:4]=H0[:4,4]=0.
        H0-=np.outer(sigma[:5],sigma[:5])
        return cost,gradient[:4],H0

    def solve(self):
        z=np.array([1.,0.,0.,0.])
        def physical(mid):
            a=brentq(lambda t:float(self.eval(t*z,mid=mid)[1]) if mid
                     else self.eval(t*z)[1][0],.01,30.,xtol=1e-12)
            return a,self.eval(a*z,mid=mid)[0]
        a,self.D0=physical(False)
        self.t0=a
        self.tm,self.Dm=physical(True)
        def system(x):
            _,g,h=self.eval(x,H=True)
            return g,h[:4,:4]
        sol=root(system,a*z,jac=True,tol=1e-11)
        x=sol.x
        D,g,H=self.eval(x,H=True)
        assert x[0]>0 and np.linalg.norm(g)<1e-9 and -1e-10<D<=self.D0+1e-10
        # Convert to (theta,aL,aR,a2,a_chi) and profile out the positive scale.
        J=np.eye(5)*x[0]
        J[:4,0]=x/x[0]
        h=J.T@H@J
        curv=h[1:,1:]-np.outer(h[1:,0],h[0,1:])/h[0,0]
        ev=eigvalsh(curv)
        assert ev[0]>0
        # Check one Hessian direction by central differencing the gradient.
        d=np.array([.5,-.25,.375,.25])
        fd=(self.eval(x+1e-5*d)[1]-self.eval(x-1e-5*d)[1])/(2e-5)
        assert np.linalg.norm(fd-H[:4,:4]@d)<1e-7
        self.x=x
        self.params=np.r_[x[0],x[1:]/x[0]]
        self.Dmin=D
        self.ev=ev
        self.Hchi=curv[3,3]
        return self

def fmt(seq):return ' '.join('%.8f'%t for t in seq)

# Exploratory inversion of *loss values*, distinct from minimization.
# Three divergence coordinates can emulate three scalar loss reports.
def tie(cuts,profile):
    ref=np.array([1.,0.,0.,0.])
    initial=cuts[0].t0
    targets=[c.D0 if profile else c.eval(initial*ref)[0] for c in cuts]
    def equations(x):
        ray=np.r_[1.,x[:3]]
        values=[]; rows=[]
        for i,c in enumerate(cuts):
            index=3+i if profile else 3
            t=x[index]
            if profile or i==0:
                D,g,H=c.eval(t*ray,H=True)
                hd=H[:4,:4]@ray
                row=np.zeros_like(x);row[:3]=g[1:]+t*hd[1:];row[index]=ray@hd
                values.append(g@ray)
                rows.append(row)
            else:D,g=c.eval(t*ray)
            row=np.zeros_like(x);row[:3]=t*g[1:];row[index]=g@ray
            values.append(D-targets[i])
            rows.append(row)
        return np.array(values),np.array(rows)
    n=len(cuts) if profile else 1
    sol=root(equations,np.r_[.4,-.2,.08,np.full(n,4.8)],jac=True,tol=1e-10)
    assert max(abs(sol.fun))<1.e-12 and np.linalg.norm(sol.x[:3])>.1
    return np.r_[1.,sol.x[:3]],sol.x[3:]

def heldout(cuts,a,profile):
    ref=np.array([1.,0.,0.,0.])
    def rate(c):
        return brentq(lambda t:c.eval(t*a)[1]@a,.01,30.)
    t=rate(cuts[0])
    return [c.eval((rate(c) if profile else t)*a)[0]-
            (c.D0 if profile else c.eval(cuts[0].t0*ref)[0]) for c in cuts]

if __name__=='__main__':
    allcuts={}
    for N in (16,18,20):
        psi=ground(N)
        cuts=[Cut(psi,N,L).solve() for L in ([6,8,10] if N==20 else [6,8])]
        allcuts[N]=cuts
        print('N L theta0 D0 theta_mid D_mid theta aL aR a2 D_min D_gain')
        for c in cuts:
            print(N,c.L,fmt([c.t0,c.D0,c.tm,c.Dm,*c.params,c.Dmin,c.D0-c.Dmin]))
            print('  profiled Hessian',fmt(c.ev),'chi %.8f'%c.Hchi,'minVar %.6e'%c.minvar)
        for c in cuts[1:]:
            print('  L=6 to',c.L,'D_phys D_free D_mid',
                fmt([c.eval(cuts[0].t0*np.array([1.,0.,0.,0.]))[0],
                c.eval(cuts[0].x)[0],c.eval([cuts[0].tm],mid=True)[0]]))
        if N==20:
            powers=np.polyfit(np.log([c.L for c in cuts]),np.log([c.ev for c in cuts]),1)[0]
            print('  finite log slopes vs L',fmt(powers))
    for profile in (True,False):
        a,t=tie(allcuts[20],profile)
        print('equal-loss probe','rate per L' if profile else 'rate at L=6 frozen',
              'aL aR a2 rates',fmt(np.r_[a[1:],t]))
        assert max(abs(np.array(heldout(allcuts[20],a,profile))))<1e-12
        print('  N=20 all three absolute differences <1e-12')
        for N in (16,18):
            print('  N',N,'held-out difference at L=6,8',fmt(heldout(allcuts[N],a,profile)))
        c=allcuts[20][1]
        # D(physical model || rival model) at L=8 using the Gibbs exponential family.
        theta=c.t0 if profile else allcuts[20][0].t0
        z=theta*np.array([1.,0.,0.,0.])
        y=(t[1] if profile else t[0])*a
        D,g=c.eval(z)
        cross=c.eval(y)[0]-D-g@(y-z)
        print('  N=20 L=8 D(physical model || rival model) %.8f'%cross)
