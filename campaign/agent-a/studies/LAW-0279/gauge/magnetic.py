from math import factorial,comb
import numpy as np
from flint import arb as R,ctx
from scipy.linalg import eigvals
import z3 as z
ctx.prec=180

def bound():
    m=R(3)/5
    q=1-m*m
    for L in [4,8,16,32]:
        cc=[(2*i*R.pi()/L).cos() for i in range(L)]
        ss=[(2*i*R.pi()/L).sin() for i in range(L)]
        a=R(0)
        for i in range(L):
            for j in range(L):
                for k in range(L):
                    w=cc[i]*cc[j]*cc[k]-ss[i]*ss[j]*ss[k]
                    a+=1/(1-q*w*w).sqrt()
        a*=2*m/(L**3)
        print('box, abs(curvature) at unit coupling',L,a.str(12))
        if L==4: assert a.contains(R(7)/5)
    # Infinite lattice. Gamma half-integer moments for independent axes.
    Q=R(0)
    N=100
    for j in range(N):
        def moment(i):
            return R(factorial(2*i)*factorial(2*(j-i)))/(4**j*factorial(i)*factorial(j-i)*factorial(j))
        w2j=sum(comb(2*j,2*i)*moment(i)**3 for i in range(j+1))
        Q+=comb(2*j,j)*(q/4)**j*w2j
    tau=q**N/(1-q)
    exact=2*m*Q.union(Q+tau)
    print('infinite abs(curvature)',exact.str(17))
    return exact

def algebra():
    C,A,m,lam,shift1,shift2=z.Reals('C A m lam shift1 shift2')
    def run(name,want,*args):
        s=z.SolverFor('QF_NRA')
        s.add(*args)
        result=s.check()
        print(name,result)
        assert result==want
    run('pair cancellation',z.unsat,2*C==0,C!=0)
    run('opposite sign induction',z.unsat,m>0,A>=1,lam>0,C==-2*lam*m*A,C>=0)
    run('same zero and first derivative',z.sat,m>0,m<1,A>=1,lam<0,shift1==0,shift2==-2*lam*m*A,shift2>0)
    run('rival at fixed coupling',z.unsat,m>0,m<1,A>=1,lam!=0,C==-2*lam*m*A,C==0)

L=4
V=L**3
sites=np.arange(V).reshape((L,)*3)
ind=np.arange(V)
plus=[np.roll(sites,-1,axis=j).ravel() for j in range(3)]
sigmas=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def curl(a):
    return np.array([a[i]+a[j,plus[i]]-a[i,plus[j]]-a[j] for i in range(3) for j in range(i+1,3)])

def step(a,lam):
    W=np.eye(2*V)
    for j in range(3):
        T=np.zeros((V,V),dtype=complex)
        T[plus[j],ind]=np.exp(1j*a[j])
        P=(np.eye(2)+sigmas[j])/2
        W=W@(np.kron(T,P)+np.kron(T.conj().T,np.eye(2)-P))
    M=-.6j*np.eye(2*V)
    U=np.block([[.8*W,M],[M,.8*W.conj().T]])
    t=lam*np.repeat((1-np.cos(curl(a))).sum(axis=0),2)
    R=np.kron(np.eye(2),np.diag(np.cos(t)))-1j*np.kron(sigmas[0],np.diag(np.sin(t)))
    return R@U

sign=np.repeat((-1.)**np.indices((L,)*3)[0].ravel(),2)
S=np.r_[sign,-sign]
def energy(a,lam):
    U=step(a,lam)
    assert np.linalg.norm(U@U.conj().T-np.eye(4*V))<1e-10
    gap=np.linalg.norm(U*(S[:,None]+S[None,:]))
    if lam==0: assert gap<1e-11
    p=-np.angle(eigvals(U))
    assert np.sum(p<0)==2*V and np.min(abs(np.sin(p)))>.5
    return sum(sorted(p)[:2*V])/V

def check():
    A=np.zeros((3,V))
    A[0]=np.cos(np.pi/2*np.indices((L,)*3)[1].ravel())
    a=np.arange(V)**2/373.
    da=np.stack([a[p]-a for p in plus])
    D=np.tile(np.repeat(np.exp(1j*a),2),2)
    local=np.zeros_like(A)
    local[0,0]=1
    for lam in [0,1,-1]:
        # Gauge covariance with nonzero field.
        U=step(.21*A,lam)
        assert np.linalg.norm(step(.21*A+da,lam)-U*D[:,None]*D.conj()[None,:])<1e-10
        assert abs(energy(.01*da,lam)+np.pi)<1e-11
        if lam: assert np.linalg.norm(U*(S[:,None]+S[None,:]))>.1
        for B,label in [(A,'wave'),(local,'one link')]:
            norm=(curl(B)**2).sum()/V
            def curv(t):
                return (energy(t*B,lam)+energy(-t*B,lam)+2*np.pi)/(t*t*norm)
            val=(4*curv(.001)-curv(.002))/3
            print('lambda, probe, measured curvature (tolerance 1e-6)',lam,label,format(0. if abs(val)<1e-6 else val,'.5f'))
            assert abs(val+1.4*lam)<1e-6, val
if __name__=='__main__':
    bound()
    algebra()
    check()
