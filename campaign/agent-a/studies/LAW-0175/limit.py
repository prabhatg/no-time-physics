import numpy as np
from scipy.special import roots_legendre,gamma
from math import pi,sqrt
def nodes(n):
    x,w=roots_legendre(n)
    return (1+x)/2,w/2
g,wg=nodes(6)
m=gamma(.25)*(3/pi)**.25/4
a=sqrt(3)/10
def expectation(R,u,v,q=48):
    n=2*pi*R**4/3
    g0,w=nodes(q)
    t=g0[:,None]*2.4
    def rate(s,r2):return (1+2*(u*s**2+v*r2)/R**2)/(1+2*u/15+4*v/5)
    def full(d):
        s=t[:,:,None]*g
        b=t[:,:,None]-s
        return 4*pi/3*t*((b**3*rate(s,d[:,:,None]**2+.6*b*b))@wg)
    d=(R-t)*g0
    h=full(d)
    vol=4*pi*2.4*w@((R-t[:,0])*((d*d*rate(t,d*d)*np.exp((n-1)*np.log1p(-h/n)))@w))
    x=t*(2*g0-1)
    d=R+x
    h=full(d)
    B=0
    # Depth s of successor, radial coordinate d-b+z
    for l,wl in zip(g,wg):
        s=(t-x)*l/2
        b=t-s
        width=(t-x)*(1-l)
        z=width[:,:,None]*g
        y=d[:,:,None]-b[:,:,None]+z
        B+=wl*(t-x)/2*width*pi/d*((y*z*(2*b[:,:,None]-z)*rate(s[:,:,None],y*y))@wg)
    assert B.min()>-1.e-12 and (B-h).max()<1.e-10
    p=B*np.exp((n-1)*np.log1p(-B/n)+B-h)
    L=4*pi*2.4*(w*2.0*t[:,0])@(d*d*rate(t,d*d)*p)@w
    return np.array([L,vol])
def normalized(R,u,v):
    A,Q=expectation(R,u,v)/(4*pi*R**2*np.array([a,m*R/3]))
    return np.array([A,A-2*Q/3])
if __name__=='__main__':
    data=np.loadtxt('counts.dat')
    mx=np.loadtxt('maxima.dat')
    for n in (32768,262144):
        r=(3*n/(2*pi))**.25
        for u,v in [(0,0),(.36,0),(-.36,0),(0,.18),(0,-.18)]:
            i=(data[:,0]==n)&(data[:,1]==u)&(data[:,2]==v)
            a1=expectation(r,u,v)
            assert np.max(abs(a1-expectation(r,u,v,80)))<1.e-7
            samples=np.array([data[i,3],mx[i]])
            print(n,u,v,'L M %.5f %.5f'%tuple(a1),'residual / SEM %.4f %.4f'%tuple((samples.mean(1)-a1)*8/samples.std(1,ddof=1)))
    print('R | u v step | raw and corrected u, raw and corrected v, raw and corrected 3u+v')
    for r in [(3*n/(2*pi))**.25 for n in (32768,262144)]+[100,1000,10000]:
        for u,v in [(.36,.18),(.0001,.0001)]:
            A=(normalized(r,u,0)-normalized(r,-u,0))/(2*u)
            B=(normalized(r,0,v)-normalized(r,0,-v))/(2*v)
            print('%.6f'%r,u,v,*['%.7f'%x for x in [*A,*B,*(3*A+B)]])
