from resolved import *
from scipy.special import roots_legendre
def follow(Ti,f,r,coeff,n):
    # A dilute perturbation above a reference bath, with spectator radiation.
    gi,si=gstar(Ti)
    T=np.geomspace(Ti,2500,n+1)
    g,s=np.array([gstar(t) for t in T]).T
    N=np.log(Ti/T)+np.log(si/s)/3
    Ht=np.sqrt((g+gi*(1/f-1)*(s/si)**(4/3))*pi*pi/90)*T*T/Mpl
    ph=r*(s/si)**(1/3)
    a=np.array([(4*per(t,p*t,30000,alpha(t),coeff)+3*per(t,p*t,100000,alpha(t),coeff)).sum() for t,p in zip(T,ph)])
    beta=a*(-np.expm1(-ph))/Ht
    tau=np.trapezoid(beta,N)
    return np.array([beta[0],max(beta),tau,np.exp(-tau)])
def lightq(t,p,n):
    # Hard center scattering window. On-shell q,g external, one spacelike leg.
    x,w=roots_legendre(n)
    u=20*(1+x);v=(2+x)/4
    Z=p*t*np.outer(u,v)/1e10
    A=(np.arcsinh(np.sqrt(Z))/np.sqrt(Z))**4
    B=(2*u*np.log1p(np.exp(-u))*w*20)@A@((2/v-2+v)*w/4)
    return 36*t**3/pi**2*alpha(t)**3/(4*pi*pi*f2)*B/6/H(t)
for t in (537000,190000,30000,5000):
    for p in [4529.66,t*3]:
        a=lightq(t,p,256);b=lightq(t,p,512)
        say('lightq_T_p_GammaH_change',t,p,b,abs(a-b))
print('dilute perturbation Ti f p0/Ti massShift initial maximum tau residual deltaTau')
for Ti,f in [(537000,1), (190000,.1),(150000,.01), (50000,.0001)]:
    for coeff in [0,1]:
        a=follow(Ti,f,4529.66/Ti,coeff,80)
        b=follow(Ti,f,4529.66/Ti,coeff,160)
        say('optical',Ti,f,4529.66/Ti,coeff,*b,abs(a[2]-b[2]))
