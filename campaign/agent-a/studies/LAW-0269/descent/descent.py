from math import *
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import beta,hyp2f1
from scipy.optimize import brentq
G=1555848.307;M=2.435e18; f=sqrt(.938272*M)
m=sqrt(32)*G**2/f
eps=m/f; h=G**2/(sqrt(3)*M*m)
r0=32**.25
t0=lambda x:sqrt(8/x**2-r0**2)
def clock(t):return sqrt((t*t+r0*r0)/(t*t+2*r0*r0))
def rstar(x):
    r=sqrt(8)/x
    return r*hyp2f1(-.25,.5,.75,32/r**4)
def tail(k,x):
    z=k*rstar(x)
    rad=1+3j/z-3/z**2;ang=1+1j/z
    a=np.array([rad,ang]); v=np.array([-3j/z**2+6/z**3,-1j/z**2])
    y=a/np.sqrt(k)
    p=-(1j*a+v)*np.sqrt(k)
    # Normalize away the phase for the incoming covariance.
    return np.array([abs(y),np.conj(y)*p/abs(y)])
def omega2(k,x):return k**2+np.array([x*x*(7*x**4-3)/4,x*x*(x**4-1)/4])[:,None]
def transfer(k,x=.03,tol=2e-10):
    def rhs(t,v):
        a,b=v.reshape(2,2,2,len(k))
        return clock(t)*np.array([-b,omega2(k,sqrt(8/(t*t+r0*r0)))*a]).ravel()
    z=np.ones((2,len(k)));u=z*0
    sol=solve_ivp(rhs,[t0(x),0],np.array([[z,u],[u,z]]).ravel(),method='DOP853',atol=tol*.01,rtol=tol)
    assert sol.success
    (a,b),(c,d)=sol.y[:,-1].reshape(2,2,2,len(k))
    return np.array([[a,b],[c,d]]),max(abs((a*d-b*c-1).ravel()))
def apply(H,q,p):
    (a,b),(c,d)=H
    y=a*q+b*p;v=c*q+d*p
    return d*y+b*v,c*y+a*v
def nout(k,q,p,x):
    y,z=tail(k,x)
    # outgoing positive frequency at x is y,-conj(z)
    return np.abs(y*p+np.conj(z)*q)**2/4
def soft(k,x=.03,tol=2e-10):
    H,err=transfer(k,x,tol)
    q,p=tail(k,x)
    n=nout(k,*apply(H,q,p),x)
    return n,err
def show(tag,*values):print(tag,*['%.8g'%v for v in values])
dt=quad(clock,0,t0(.03))[0]
drag=6*h*8*sqrt(2)*2**.75/4*beta(.75,1.5)
def dwell(delta):
    # exact period via hypergeometric, using 1−e as argument after continuation
    from scipy.special import gamma
    a,b=3/8,7/8
    p=gamma(-.25)/gamma(1-a)/gamma(1-b)
    q=gamma(.25)/gamma(a)/gamma(b)
    return 2*pi*(p*hyp2f1(a,b,1.25,delta)+q*delta**(-.25)*hyp2f1(1-a,1-b,.75,delta))
def modes(L,seed=268):
    n=ceil(.9*L/(2*pi))
    rng=np.random.default_rng(seed)
    ks=[];g=[]
    for i in range(n+1):
        for j in range(-n,n+1):
            for l in range(-n,n+1):
                v=np.array([i,j,l])
                if (i,j,l)<=(0,0,0) or np.linalg.norm(v)*2*pi/L>.9:continue
                ks.append(v)
                t=rng.standard_normal((2,4));g.append(t[0]+1j*t[1])
    return np.array(ks),np.array(g).T
def box(L,N,seed=268):
    ks,g=modes(L,seed)
    k=2*pi/L*np.linalg.norm(ks,axis=1)
    k1=2*N/L*np.linalg.norm(np.sin(pi*ks/N),axis=1) if N else k
    K,inv=np.unique(np.round(k1,12),return_inverse=True)
    x=.03
    H,err=transfer(K,x)
    w=np.sqrt(omega2(k,x))
    H=H[:,:,:,inv]
    y,z=tail(k1,x)
    ni=nout(k1,*apply(H,y,z),x)
    nh=nout(k1,*apply(H,1/np.sqrt(w),-1j*np.sqrt(w)),x)
    # half space, two conjugate Fourier cells, full kinetic normalization
    factor=8*eps**2/L**3
    q,p=g[:2]/np.sqrt(w),g[2:]*np.sqrt(w)
    q2,p2=apply(H,q,p)
    ener=factor*(abs(p2)**2+omega2(k1,x)*abs(q2)**2-abs(p)**2-omega2(k1,x)*abs(q)**2)
    # counterfactual for an incoming covariance transported to x
    qb=y*g[:2];pb=z.real*g[:2]-z.imag*g[2:]
    q3,p3=apply(H,qb,pb)
    alt=factor*(abs(p3)**2+omega2(k1,x)*abs(q3)**2-abs(pb)**2-omega2(k1,x)*abs(qb)**2)
    mean=8*factor*k1*ni
    mask=k<1.01*2*pi/L
    deficit=ener.sum()+drag
    show('L N modes first seed seedTail mean firstFrac instantMean delta turn time wronsk',L,N,len(k),ener[:,mask].sum(),ener.sum(),alt.sum(),mean.sum(),mean[:,mask].sum()/mean.sum(),(8*factor*k1*nh).sum(),deficit,(deficit/(1+sqrt(1-deficit)))**.25,dt+dwell(deficit)/2,err)
    return deficit
if __name__=='__main__':
    show('h m/f dt drag period',h,eps,dt,drag,dwell(drag))
    for L,N in [(40,24),(40,32),(40,48),(40,0),(56,32),(56,0),(80,0),(120,0),(160,0)]:
        box(L,N)
    for k in [.20,.10,.05,.025,.0125,.00625,.003125,.0015625]:
        x=min(.03,k)
        n,e=soft(np.array([k]),x,1e-11)
        show('k nrad nang k6nrad k2nang wronsk',k,*n[:,0],k**6*n[0,0],k**2*n[1,0],e)
