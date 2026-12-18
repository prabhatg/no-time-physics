"""Line versus threshold. Local information at a half-and-half mixture."""
import numpy as np
from scipy.special import roots_legendre
def fisher(s,n):
    # x∈[0,1], density 5/4 x^1/4. x=t^4.
    r,w=roots_legendre(n)
    t=(1+r)/2
    u=(1+2*12*s)*t-12*s
    wu=w*(1+2*12*s)/2
    wx=5*t**4*w/2
    d=u[:,None]-t**4
    def phi(y):return np.exp(-.5*(y/s)**2)/(s*np.sqrt(2*np.pi))
    P=phi(u)
    Q=phi(d)@wx
    R=(Q+P)/2
    dl=Q-P
    dc=((d*phi(d))@wx+u*P)/(2*s**2)
    info=lambda a,b:np.dot(wu,a*b/R)
    I=info(dl,dl)
    cond=I-info(dl,dc)**2/info(dc,dc)
    # Gaussian closest to Q with fixed width and free location has mean 5/9.
    kl=np.dot(wu,Q*np.log(Q/phi(u-5/9)))
    assert abs(np.dot(wu,R)-1)<1.e-10 and kl>0 and cond>0
    return np.array([I,cond,1/np.sqrt(1000*cond),kl])
for s in (.05,.2,1.,4.):
    a=fisher(s,500)
    b=fisher(s,800)
    assert np.max(abs(a-b))<2e-8
    print('sigma/W',s,'I fixed, profiled, local error N=1000, KL',*('%.8g'%x for x in b))
