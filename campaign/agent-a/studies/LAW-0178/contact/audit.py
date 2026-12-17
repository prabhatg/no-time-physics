"""G-state boundary modes, four-arm detector and F battery. No parent imports."""
import numpy as np
from scipy.special import exp1, xlogy
from scipy.optimize import brentq
from math import pi, log
import z3 as z

def entropy(n):
    return xlogy(1+n,1+n)-xlogy(n,n)

def restricted(q,p):
    # independently restrict full correlations in real space to spacing 2
    N=q.shape[0]
    m=N//2
    u,v=np.indices((m,m)).reshape(2,-1)*2
    def block(A):
        return np.fft.ifft2(A).real[(u[:,None]-u)%N,(v[:,None]-v)%N]
    Q,P=block(q),block(p)
    O=np.zeros_like(P)
    I=np.eye(m*m)
    a=1j*np.block([[O,I],[-I,O]])@np.block([[Q,P],[P,P]])
    vs=np.sort(np.linalg.eigvals(a))
    assert abs(vs.imag).max()<1e-12
    return vs.real[m*m:]

def ledger(x,scale=1):
    a=x*scale/(4*pi)
    return np.array([np.exp(-a).sum(),-.5*exp1(a).sum(),np.exp(-2*a).sum()])/(x.size+1)

def doheat(x):
    D,C,D2=ledger(x)
    assert D<.99 and C<-.505
    boundary=brentq(lambda c:ledger(x,c)[1]+.505,.05,30.)
    Dmax=ledger(x,boundary)[0]
    assert Dmax<.74
    # pick a simultaneous two-parameter match and test it out of sample
    match=brentq(lambda c:np.dot([1,2,0],ledger(x,c)),.05,80.)
    a,b,d=ledger(x,match)
    assert abs(b/a+.5)<1e-10 and abs(d/a-.5)>.005
    print(' D %.9f C %.9f W %.9f D2 %.9f'%(D,C,2+12*C,D2))
    print(' C lower edge scale %.8f maximal D %.8f joint scale %.8f density %.8f D2 %.8f'%(boundary,Dmax,match,1/a,d/a))

def arrays(L):
    # normal x, transverse y,z, translationally invariant torus
    f=np.exp(2j*pi*np.arange(L)/L)
    y=f[:,None]; w=f[None,:]
    d=abs(1-y)**2+abs(1-w)**2
    q=np.zeros_like(d); p=q.copy(); normal=q.copy()
    diag=adjacent=opposite=0.
    # four currents indexed +y,-y,+z,-z, all on same +x base edge
    for k,a in enumerate(f):
        r=d+abs(1-a)**2
        s=r/16
        gap=np.sqrt(s*(1-s))
        if k==0:gap[0,0]=1; r[0,0]=1
        E=1/(2*gap*L)
        q+=E*d/4
        p+=E*s*d/4
        normal+=E*s*(d/r)
        # common x link and orthogonal returning edges
        diag+=np.sum(E*(abs(1-y)**2+abs(a-1)**2))/L**2
        adjacent+=np.sum(E*((1-y).conj()*(1-w)).real)/L**2
        opposite+=np.sum(E*(((1-y).conj())**2-y.conj()*abs(a-1)**2).real)/L**2
    assert abs(diag-4*q.mean())<1.e-11
    assert abs(diag-16*normal.mean())<1.e-11
    print('L',L,'plane probes',L**2//4)
    doheat(normal[normal>0])
    def alias(t):
        return t.reshape(2,L//2,2,L//2).mean(axis=(0,2))
    Q,P=alias(q),alias(p)
    assert np.allclose(alias(d/4),1,atol=1e-14,rtol=0)
    nu=np.sqrt(P*(Q-P))
    assert np.min(nu)>.5
    if L==8:
        assert abs(np.sort(nu.ravel())-restricted(q,p)).max()<1e-11
    S=entropy(nu-.5)
    assert S.mean()<2.10565
    print(' nu min %.9f max %.9f S total %.9f per mode %.9f per site %.9f'%(
        nu.min(),nu.max(),S.sum(),S.mean(),S.mean()/4))
    print(' current covariance diag %.9f adjacent %.9f opposite %.9f'%(diag,adjacent,opposite))
    coin=np.ones((4,4))*.5-np.eye(4)
    assert np.array_equal(coin.T@coin,np.eye(4))
    previous=2
    for c in [0,1,2]:
        wa=np.exp(-c*c*(diag-adjacent)); wo=np.exp(-c*c*(diag-opposite))
        gram=np.array([[1,wo,wa,wa],[wo,1,wa,wa],[wa,wa,1,wo],[wa,wa,wo,1]])
        assert np.linalg.eigvalsh(gram)[0]>-1.e-11
        total=2*wa+wo
        probs=[]
        for j in range(32):
            phase=np.exp(2j*pi*j/32)
            u=coin[:,0].astype(complex)
            u[0]*=phase
            weights=coin*u
            clicks=np.diag(weights@gram@weights.conj().T).real
            assert np.min(clicks)>=-1.e-11 and abs(clicks.sum()-1)<1.e-11
            assert abs(clicks[0]-(4+2*total*(1+phase.real))/16)<1.e-11
            probs.append(clicks[0])
        vmax,vmin=max(probs),min(probs)
        V=(vmax-vmin)/(vmax+vmin)
        assert abs(V-total/(2+total))<1.e-11 and V<previous
        previous=V
        print(' q',c,'adj %.12g opp %.12g Pmax %.12g Pmin %.12g V %.12g'%(wa,wo,vmax,vmin,V))
        if c==0:print(' missed unit visibility forecast',abs(V-1)>1.e-11)
    return S.mean()

densities=[arrays(n) for n in (8,16,32,64,128)]
assert abs(densities[-1]-densities[-2])<.001

def h(x):
    return -x*log(x)-(1-x)*log(1-x)
u=.25
for step in (1.e-3,1.e-5):
    deriv=(h(u+step)-h(u-step))/(2*step)
    assert abs(deriv-log(3))<1.e-4
    print('battery field and reservoir S each %.10f coherent MI %.10f mixed MI %.10f dS %.10f error %.3g'%(
        h(u),2*h(u),h(u),deriv,abs(deriv-log(3))))

print('Z3',z.get_version_string())
def check(label,expect,*constraints):
    solver=z.Solver()
    solver.add(*constraints)
    ans=solver.check()
    print(label,ans)
    assert ans==expect
x,y,a,b,s,v=z.Reals('x y a b s v')
check('unit neutral impossible',z.unsat,s==3,(2+s)*v==s,v==1)
check('unit with extra attenuation',z.sat,x==3*a,y==1,a>=0,a<=1,(x-y)**2==0,(x+y)**2>0)
print(' amplitudes reference 1 marked 1 in raw units (raw 3:1, reference attenuated by 1/3)')
check('first-order work lost without battery',z.unsat,x>0,y==0,4*x+4*y==0)
check('click visibility is strictly monotone',z.unsat,x>y,y>=0,(2+x)*a==x,(2+y)*b==y,a<=b)
# x = proposed scale, y = scale reaching C=-.505. a=D(x), b=D(y), v=C(x)
check('heat positive scale exclusion after monotonic bounds',z.unsat,
      x>0, y>0, z.Implies(x<y,200*v < -101), z.Implies(x>=y,a<=b),
      100*b<74,100*a>=99,200*v>=-101)
