"""Mean action on a common Poisson process. Units are conformal past depth at tip."""
import numpy as np
from scipy.special import roots_legendre,beta,comb
from math import sqrt
pi=np.arccos(np.longdouble(-1))
from functools import lru_cache
names=['flat','deS','rad','neg']
def scale(i,t):
    return [lambda: t*0+1,lambda:1/(1-.6*t),lambda:1+.6*t,lambda:1-.25*t*t][i]()
@lru_cache(None)
def gl(n):
    if n>=120:
        x=roots_legendre(n)[0].astype(np.longdouble)
        for _ in range(3):
            a,b=x*0+1,x
            for j in range(2,n+1):a,b=b,((2*j-1)*x*b-(j-1)*a)/j
            d=n*(a-x*b)/(1-x*x)
            x-=b/d
        w=2/((1-x*x)*d*d)
    else:x,w=roots_legendre(n)
    return (x+1)/2,w/2
# angularly integrated polynomial moments of the boosted diamond
@lru_cache(None)
def rules(i):
    p=np.polynomial.Polynomial([[1],[1],[1,.6],[1,0,-.25]][i])**4
    return [(j,p.deriv(j)/float(__import__('math').factorial(j)),
              [comb(j,b)*64*3*beta(j-b+1,b+4)/(2**(j+4)*(b+1)*(b+3)) for b in range(0,j+1,2)])
            for j in range(0,p.degree()+1,2)]
def volume(i,t,s,T,r,sig):
    if i==0:return pi/24*sig**2
    if i==1:
        z=.09*scale(i,t)*scale(i,s)*sig
        # log(1+z)-z/(1+z) = sum_{k>=2} (z/(1+z))^k/k
        y=z/(1+z)
        return 4*pi/(3*.6**4)*y*y*np.polynomial.polynomial.polyval(y,[1/k for k in range(2,15)])
    m=(s+t)/2
    avg=0
    for j,poly,co in rules(i):
        avg=avg+poly(m)*sum(c*T**(j-2*b)*r**(2*b) for b,c in enumerate(co))
    return pi/24*sig**2*avg
def kernel(i,t,T,k,L,layer,n):
    # dimensionless fraction y=(T-r)/T. Resolves the near-null boundary.
    u,w=gl(n)
    T=T[...,None];t=t[...,None];s=t-T
    A=1+(T*scale(i,t-T/2)/L)**2
    den=A*(1-u)+u
    y=u/den
    r=T*(1-y)
    v=volume(i,t,s,T,r,T*T*y*(2-y))/L**4
    f=np.exp(-v)
    if layer:f*=1-9*v+8*v**2-4*v**3/3
    return (4*pi*T*scale(i,s)**4*(w*A/den**2*r*r*f*np.sinc(k*r/pi)).sum(axis=-1,keepdims=True))[...,0]
def measures(i,L,ell,n,k,o,radial=None,outer=None):
    radial=radial or o
    # Exponential resolution near T=0 in the outer and inner integrations.
    x,w=gl(outer or o)
    def grid(t,h):
        z=np.arcsinh((t+1)/h)
        return h*np.sinh(z*x),h*z*np.cosh(z*x)*w
    T,wt=grid(np.array(0.),L)
    wall=kernel(i,np.array(0.),T,k,L,True,outer or radial)
    ts=np.r_[0.,-T][:,None].astype(float)
    x,w=gl(o)
    R,W=grid(ts,ell)
    link=kernel(i,ts,R,k,ell,False,radial)
    vals=(W*link*(1+ts-R)**n).sum(axis=1)/(2*pi*sqrt(6)*ell**2)
    dp=4/sqrt(6)/L**2*(vals[0]-(wt*wall)@vals[1:]/L**4)
    return vals[0],dp
def limit(i,n,k,order=80):
    u,b=gl(order)
    s=u-1
    T=-s
    f=scale(i,s)**3*u**n
    S=T*np.sinc(k*T/pi)
    C=np.cos(k*T)
    y=s[:,None]*(1-u)
    a=scale(i,y)
    ap=[0,.6*a*a,.6,-y/2][i]
    app=[0,.72*a**3,0,-.5][i]
    B=6*b*u*(1-u)
    W=a**4@B
    W1=(4*a**3*ap*u)@B
    W2=((12*a**2*ap**2+4*a**3*app)*u**2)@B
    H=scale(i,s)/np.sqrt(W)
    J=[0,.6,.6,0][i];K=[0,.72,0,-.5][i]
    d=H*(J-W1/(2*W))
    dd=H*(K-J*W1/W-W2/(2*W)+.75*(W1/W)**2)
    p=b@(S*f*H)
    tr=b@(f*(dd*S+2*d*C))
    return np.array([p,1+tr+2*K*p,tr,2*K*p])
if __name__=='__main__':
    for i,name in enumerate(names):
        for n,k in [(6,0),(8,4)]:
            out=limit(i,n,k)
            assert max(abs(out-limit(i,n,k,48)))<1e-10
            print(name,n,k,'P DP transport curvature',*(round(float(x),10) for x in out))
            for L,ratio in [(.30,2),(.15,1),(.075,2),(.0375,1),(.01875,2),(.009375,1),(.0046875,2),(.00125,1),(.00125,2),(.0009,1),(.0009,2)]:
                a=np.array(measures(i,L,L/ratio,n,k,48,72,164))
                b=np.array(measures(i,L,L/ratio,n,k,60,88,196))
                print('L ratio P DP drift_pass error %.8g %d %.10g %.8f %d %.6f'%(L,ratio,*b,max(abs(a-b))<2e-5,b[1]-out[1]))
                assert max(abs(a-b))<2e-5
                if L==.0009: assert abs(b[1]-out[1])<.001
                if i==2:assert out[2]<-.001
    for o in (44,64):
        print('rejected low order flat at .0046875',o,round(float(measures(0,.0046875,.0046875/2,6,0,o)[1]),4))
