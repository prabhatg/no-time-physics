"""One-loop neutral-scalar chirality-flipping self energy at p_ext=0.
Physical sign depends on theta convention. We use absolute shifts in tests."""
from model import *
from math import pi,log,hypot,sqrt
from scipy.integrate import quad
from scipy.special import ndtr,ndtri
MP=2.435e18
def scalar(r,L,rot):
    t=r['t']
    M0=L/hypot(1,t)
    v=174*sqrt(2)
    u=100*L
    b=r['B']*np.exp(1j*rot)
    f=M0*b.real/u
    g=M0*b.imag/u
    Y=r['Y']
    F=np.block([[174*Y,np.zeros((3,1))],[M0*b[None,:],np.array([[M0]])]])
    G=np.zeros((3,4,4),complex)
    G[0,:3]=F[:3]/v
    G[1,3,:3]=f
    G[2,3,:3]=1j*g
    # 125 GeV light eigenmass. Even singlet mixes with h, odd singlet diagonal.
    mixing=.01*v*u
    delta=(u*u-125**2)
    S=np.array([[125**2+mixing**2/delta,mixing,0],[mixing,u*u,0],[0,0,u*u]])
    s,O=np.linalg.eigh(S)
    assert abs(s[0]/125**2-1)<1e-9
    U,d,Vh=np.linalg.svd(F)
    left=U.conj().T
    # Scalar loop uses + integral log times the matrix product.
    def fun(w,x):
        if abs(x-w)<1e-8*w:return np.log(w)
        return (w*np.log(w)-x*np.log(x))/(w-x)-1
    # Cyclic trace cancels all except G0 ... G1. Compute this also without cancelling.
    raw=0j
    analytic=0j
    for i in range(3):
        H=np.einsum('a,aij->ij',O[:,i],G)
        B=left@H@Vh.conj().T
        y=np.array([fun(s[i]/L**2,x/L**2) for x in d*d])
        raw+=np.sum((B*B.T)*(d[None,:]/d[:,None])*y[None,:])
        analytic+=O[0,i]*O[1,i]*(G[1]@F.conj().T@U@np.diag(y)@left)[3,3]/v
    # Independent Feynman-parameter quadrature of the reduced expression.
    val=0j
    for n,m in enumerate(d):
        z=(m/L)**2
        def integrand(t):
            return log((z*t+(1-t)*s[2]/L**2)/(z*t+(1-t)*s[0]/L**2))
        # Piecewise resolution of the endpoint for light fermions.
        pts=[1-10.**(-i) for i in range(1,15)]
        y=quad(integrand,0,1,points=pts,epsabs=1e-11,limit=300)[0]
        val+=(G[1]@F.conj().T@U)[3,n]*left[n,3]*mixing/(s[2]-s[0])*y/v
    fac=16*pi*pi
    a,b1,c=[z.imag/fac for z in [raw,analytic,val]]
    # Direct double-precision trace is cancellation-prone. Check full matrix at 65 digits.
    from mpmath import mp
    mp.dps=65
    Fm=mp.matrix(F.tolist())
    lam,Q=mp.eighe(Fm*Fm.H)
    sigma,P=mp.eigsy(mp.matrix(S.tolist()))
    def integ(x,y):
        return (x*mp.log(x)-y*mp.log(y))/(x-y)-1
    def kernel39(x,y):
        z=mp.sqrt(y*y-4*x*y)
        r=(y+z)/(2*x)
        t=y/(x*r)
        def prim(a):return a*mp.log(a)-a
        return mp.log(x)+mp.re(sum(prim(1-h)-prim(-h) for h in [r,t]))
    tot=mp.mpc(0)
    kernel_check=mp.mpc(0)
    for i in range(3):
        W=Q*mp.diag([integ(x/L**2,sigma[i]/L**2) for x in lam])*Q.H
        Gm=sum([mp.matrix(G[j].tolist())*P[j,i] for j in range(3)],mp.zeros(4))
        R=Fm**-1*Gm*Fm.H*W*Gm
        tot+=sum(R[j,j] for j in range(4))
        W2=Q*mp.diag([kernel39(x/L**2,sigma[i]/L**2) for x in lam])*Q.H
        R2=Fm**-1*Gm*Fm.H*W2*Gm
        kernel_check+=sum(R2[j,j] for j in range(4))
    direct=float(tot.imag/(16*mp.pi**2))
    assert abs(direct-c)<max(1e-24,1e-4*abs(direct)),(direct,c)
    assert abs(a-direct)<2e-14
    assert abs(b1-c)<max(1e-22,1e-5*abs(c)),(b1,c)
    ll=-np.dot(f,g)*.01*log(u/L)/(8*pi*pi)
    return abs(direct),abs(ll),float(abs(kernel_check.imag/(16*mp.pi**2)))
def powerlike(theta,m,w):
    a=theta*1e13/hypot(1.1,.2)
    sd=hypot(1,a*w)
    z=ndtri(.975)
    return np.exp(-.5*(a*m/sd)**2)/sd,ndtr((-z-a*m)/sd)+ndtr((a*m-z)/sd)
convs=[(.00148,hypot(.00014,.00031)),(.005,hypot(.0004,.0008))]
def odds(theta):
    for m,w in convs:
        lr,p=powerlike(theta,m,w)
        # Signed coefficient in [-1,1]. Linear in small angle.
        bf=quad(lambda x:powerlike(theta*x,m,w)[0],0,1,epsabs=1e-13)[0]
        print('k, unit LR, power, free/zero BF',fmt(m,lr,p,bf))
if __name__=='__main__':
    for k in [2,0,1]:
        print('isolated',k+1)
        highr=build(high,k)
        theta=abs(highr['slope'])*M/MP
        print('A high',fmt(theta))
        odds(theta)
        r=build(low,k)
        for L in [2000,20000]:
            theta=abs(r['slope'])*L/hypot(1,r['t'])/MP
            print('A low, L, shift',fmt(L,theta))
            odds(theta)
            a,ll,ap=scalar(r,L,0)
            b,bl,bp=scalar(r,L,pi/4)
            print('finite, log, rotated finite, rotated log',fmt(a,ll,b,bl))
            print("Eq39 kernel and rotated",fmt(ap,bp))
            assert ll<1e-21
            for t in [a,b]:
                print('loop LR power both',fmt(*(v for m,w in convs for v in powerlike(t,m,w))))
