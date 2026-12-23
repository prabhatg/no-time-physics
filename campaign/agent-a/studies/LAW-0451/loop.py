"""Dimensionless H14. Independent mechanical, field and analogue checks."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import j0,j1,ndtr
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
def say(s,*x):
    print(s,*('%.10g'%z for z in x))
def trajectory(Q,N,phi,boost):
    # A=2πμ=1, z=(R,P,theta), boost here is H/M at the outer turning point.
    A=1.
    x=Q*np.exp(-phi)
    y=N*np.exp(phi)
    B=(x*x+y*y)/2
    M=2*np.sqrt(A*B)
    H=M*boost
    r=(H+np.sqrt(H**2-M*M))/(2*A)
    period=np.pi*H/A
    def gradient(t,z):
        R,P,_=z
        V=A*R+B/R
        E=np.hypot(V,P)
        return P/E,-V*(A-B/R**2)/E,V*Q*np.exp(-2*phi)/(R*E)
    t=np.linspace(0,period,801)
    sol=solve_ivp(gradient,[0,period],[r,0.,0.],method='DOP853',rtol=1e-12,atol=1e-13,t_eval=t)
    R,P,theta=sol.y
    mid=(H**2-2*A*B)/(2*A*A)
    exact=mid+(r**2-mid)*np.cos(2*A*t/H)
    assert sol.success
    assert np.max(abs(R**2-exact))<1e-7
    assert np.max(abs(np.hypot(P,A*R+B/R)-H))<1e-7
    assert abs(theta[-1]-2*np.pi*Q*np.exp(-2*phi))<1e-7
    back=solve_ivp(gradient,[0,-period],sol.y[:,-1],method='DOP853',rtol=1e-12,atol=1e-13)
    assert np.max(abs(back.y[:,-1]-[r,0.,0.]))<1e-7
    return H,period,theta[-1]/(2*np.pi)
def shapes():
    for b in [-1,-.8,0,.8,1]:
        for m in range(1,41):
            roots=np.roots([1,b*m,-(m*m+1),-b*m*(m*m-1)])
            assert max(abs(roots.imag))<1e-7
            if b==.8 and m==2:say('m=2 roots',*sorted(roots.real))
    print('200 mode triplets real to 1e-7')
def cavity():
    # 16 sites periodic, alternating nonzero or neutral sources, finite-cell regularization.
    n=16
    L=2*np.eye(n)-np.roll(np.eye(n),1,0)-np.roll(np.eye(n),-1,0)
    for mix in [False,True]:
        Q=np.ones(n)
        N=Q.copy()
        if mix:
            Q[::2]=2
            N[1::2]=2
        for seed in range(32):
            p=np.random.default_rng(seed+451).uniform(-1,1,n)
            def field(p):
                x,y=(Q*np.exp(-p))**2,(N*np.exp(p))**2
                M=np.sqrt(x+y)
                a=(y-x)/(x+y)
                return L@p+M*a,L+np.diag(M*(2-a*a)),M*a
            for _ in range(30):
                h,D,r=field(p)
                if np.linalg.norm(h)<1e-12: break
                p-=np.linalg.solve(D,h)
            assert np.linalg.norm(h)<1e-10 and abs(sum(r))<1e-9
            if not mix:assert np.max(abs(p))<1e-10
            else:assert min(r)<0<max(r)
        if mix:say('mixed phi1 phi2 net source by site 1 and 2',*p[:2],*r[:2])
    print('32 identical and 32 mixed field equilibria verified')
def rival():
    # Direct Legendre transform at fixed Q=1. Coordinates s in [0,2π).
    # R*=1, μ=5/(4π), K=1/(2π), ω*=1, N=2.
    K=1/(2*np.pi)
    mu=5*K/2
    star=-1.5*K
    def energy(R,lam):
        def force(w):
            X=K*(w*w-4/R**2)/2
            return 2*np.pi*R*K*w*(1+lam*(X-star)/mu)-1
        w=brentq(force,.3,2.,xtol=1.e-14)
        X=K*(w*w-4/R**2)/2
        return w-2*np.pi*R*(-mu+X+lam*(X-star)**2/(2*mu))
    for lam in (0,.25):
        V=lambda x:energy(x,lam)
        vals=[]
        for h in (.01,.005,.0025):
            r=(-V(1+2*h)+16*V(1+h)-30*V(1)+16*V(1-h)-V(1-2*h))/(12*h*h*V(1))
            vals.append(r)
        assert abs(vals[-1]-(1 if lam==0 else 46/55))<1e-7
        say('lambda E ratio refinement',lam,V(1),*vals)
    d=(1-46/55)/2-.02
    z=d*np.sqrt(32)/.12
    say('decision midpoint z size power info expected_logBF',101/110,z,ndtr(-z),ndtr(z)-.002,32/.12**2,2*z*z)
    say('0450 filtered-rate check',(1-(np.sqrt(3)-1)**2/12)**2)
def radiation():
    f=lambda x:j0(x)+x*j1(x)
    C=quad(lambda z:f(np.sqrt(1-z*z))**2,0,1,epsabs=1e-13)[0]
    z,w=leggauss(96)
    # Independently integrate the azimuth and differentiate by changing radius.
    co=np.cos(np.arange(256)*np.pi/128)
    form=lambda a:np.cos(np.outer(np.sqrt(1-z*z)*a,co)).mean(axis=1)/a
    eps=1.e-5
    grad=(form(1+eps)-form(1-eps))/(2*eps)
    assert abs(C-.5*w@(grad**2))<1e-8
    say('exploratory radiation coefficient',C)
if __name__=='__main__':
    for q,n,phi in [(1,2,0.),(2,1,.2),(3,3,-.1)]:
        for x in (1.01,1.2,2.):
            say('Q N phi H/M H T turns',q,n,phi,x,*trajectory(q,n,phi,x))
    shapes()
    cavity()
    rival()
    radiation()
    # Secondary prospective comparison, squared E2/E1 at w=.5 or .25.
    z2=(.375-.1)*np.sqrt(32)/.5
    say('sector midpoint z size power info_w expected_logBF',2.125,z2,ndtr(-z2),ndtr(z2)-.002,32*9/.5**2,2*z2**2)
