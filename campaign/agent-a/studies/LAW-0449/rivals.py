"""Independent checks of controlled visibility, energy, clock composition and lab power."""
import numpy as np
import math
from scipy.stats import poisson,binom
from scipy.linalg import expm
from fit import systems
def coupled():
    rng=np.random.default_rng(449)
    def herm(n):
        a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        return (a+a.conj().T)/2
    for n in [2,3,6,9]:
        for _ in range(64):
            H,K=herm(n),herm(n)
            A=1j*(K@H-H@K)
            cost=0
            for r in [.2,1.,1.7]:
                U=expm(1j*herm(n))
                A+=r*(U.conj().T@H@U-H)
                cost+=.5*r*np.linalg.norm(H@U-U@H)**2
            assert abs(np.trace(H@A)+cost)<1e-9
    print('256 random full Hamiltonians trace identity verified at 1e-9')
    X=np.array([[0.,1.],[1.,0.]])
    for x in [.01,.5,1.2]:
        H=3*np.eye(2)+.07*X
        A=np.zeros_like(H,dtype=complex)
        for u in [np.diag([1.,np.exp(1j*x)]),np.diag([np.exp(1j*x),1.])]:
            A+=u.conj().T@H@u-H
        assert np.max(abs(A+2*(1-math.cos(x))*.07*X))<1e-14
        U=expm(-1j*H*x/6)
        assert np.max(abs(U.conj().T@H@U-H))<1e-13
    print('pair work sign and composite energy checks pass')
def echo(mu):
    # The union of CDF edges integrates comonotone counts exactly up to clipped tails.
    lo=lambda m:int(max(0,m-10*math.sqrt(m)-20))
    hi=lambda m:int(m+10*math.sqrt(m)+60)
    a,b=[poisson.cdf(np.arange(lo(m),hi(m)),m) for m in [mu/2,mu]]
    edges=np.unique(np.r_[0.,a,b,1.])
    h,t=[np.searchsorted(c,edges[:-1],side='right')+lo(m) for c,m in [(a,mu/2),(b,mu)]]
    weight=np.diff(edges)
    x=math.acos(1-1/mu)
    E=lambda n:abs(weight@np.exp(1j*x*n))
    assert abs(E(t)-math.exp(-1))<1e-9 and abs(E(h)-math.exp(-.5))<1e-9
    print('mean %.0f Ramsey %.7f independent_echo %.7f quantile_echo %.7f'%(mu,E(t),E(h)**2,E(2*h-t)))
    return E(2*h-t)
def test():
    # Signed binary readout. Reject if mean > .52.
    n=1100
    k=n*76//100
    e=math.exp(-1)
    b=math.exp(-(3-2*math.sqrt(2)))
    print('Hoeffding size %.8g power %.8g'%(math.exp(-n*.1**2/2),1-.002-math.exp(-n*.102**2/2)))
    print('binomial size %.8g power %.8g'%(binom.sf(k,n,.71),binom.sf(k,n,.811)-.002))
    p,q=.71,.811
    print('expected log BF at conservative endpoints %.6g'%(n*(q*math.log(q/p)+(1-q)*math.log((1-q)/(1-p)))))
    print('Fisher for log scale at amplitude .8 and exponent one %.6g'%(n*(.8*e)**2/(1-(.8*e)**2)))
    print('limiting echo %.8g'%b)
    for m in [4,16,256,4096,65536,1048576]:
        ans=echo(m)
    assert abs(ans-b)<2e-6
    # Replay the old coupled modes with a centered kick.
    for g in [0,.2]:
        M=np.array([[1.,g],[g,1.]])
        vals=2/np.linalg.eigvalsh(M)[::-1]
        print('control g %.2g rates %.7g %.7g'%(g,*(2*np.arcsin(np.sqrt(vals)/2))))
    for name,E,B,nu,x,g,L,y,s in systems():
        # 50% count resolution control at optimal noninteger stopping phase.
        assert abs(np.cos(x/2))>.999999999
        print(name,'broad_mark_bound_per_s %.8g'%(g*4/math.pi**2))
if __name__=='__main__':
    coupled()
    test()
