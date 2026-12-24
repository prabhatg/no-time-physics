"""Transfer beyond 0295, an independent smeared-potential integral, and data controls."""
import numpy as np
from scipy.special import ive,ndtr
from scipy.interpolate import BSpline
from scipy.integrate import quad
from scipy.stats import norm,binom
from math import pi,sqrt,sin,cos,exp,log
from exchange import out
p=4
B=BSpline.basis_element(np.arange(6)-2.5,extrapolate=False)
def stencil(z):
    i=np.arange(round(z)-2,round(z)+3)
    W=B(z-i)
    assert abs(W.sum()-1)<1e-13 and abs(W@i-z)<1e-12
    assert abs(W@(i-z)**2-5/12)<2e-12
    return i,W,B(z-i,nu=1)
def potential(r):
    # convolution of the deposit at zero with the translated readout and its derivative
    i0,b0,_=stencil(0)
    data=[]
    for z in r:
        i,w,v=stencil(z)
        data.append((abs(np.arange(i[0]-2,i[-1]+3)),np.convolve(w,b0),np.convolve(v,b0)))
    # t=z^2/(1-z)^2 to resolve the algebraic tail
    def integrand(z,axis):
        t=z*z/(1-z)**2
        f=2*z/(1-z)**3
        for j,(i,w,v) in enumerate(data):
            f*=(v if j==axis else w)@ive(i,2*t)
        return f
    return np.array([quad(integrand,0,1,args=(j,),epsabs=1e-15,epsrel=2e-10,limit=180)[0] for j in [-1,0,1,2]])
theta=pi/8
n=np.array([cos(theta),sin(theta),0])
e=np.array([-n[1],n[0],0.])
C=sum(n**4)
for R in [8.,12.,16.,24.,32.,48.,64.]:
    k=2/R
    q=k*n
    X=sum(np.sin(q/2)**2)
    vel=np.sin(q)/(2*sqrt(X)*sqrt(1-X/4))
    T=e@vel/k**2
    P=potential(n*R)
    F=4*pi*R**4*(P[1:]@e)
    K=(4*pi*R*P[0]-1)*R**2
    fc=2*pi*R**4*sum(e[i]*(potential(n*R+np.eye(3)[i])[0]-potential(n*R-np.eye(3)[i])[0]) for i in range(2))
    out('R K F walkoff ratio central',R,K,F,T,F/T,fc)
assert abs(F/T+15)<.12 and abs(fc)<.01
# k_XYZZ=(a^2/12) sum_A X_A Y_A Z_A^2. Published marginal expressed in 1e−9 m².
y=-1.
sigma=.5
r=np.array([[.5,-.5,1/sqrt(2)],[.5,-.5,-1/sqrt(2)],[1/sqrt(2),1/sqrt(2),0]])
assert np.allclose(r@r.T,np.eye(3)) and abs(np.prod(r,axis=0)@r[2]-.25)<1e-13
def loglr(h):return h*(2*y-h)/(2*sigma**2)
for sign in [-1,0,1]:
    delta=lambda a:sign*.001*a*a/48
    out('tilt lnLR_at_10um BF_0to10 Fisher_a2_um',sign,loglr(delta(10)),quad(lambda a:exp(loglr(delta(a))),0,10)[0]/10,(delta(1)/sigma)**2)
# Haar via projected random orthonormal axes. Antithetic X/Y sign reversal.
rng=np.random.default_rng(461)
u=rng.normal(size=(65536,3))
u/=np.linalg.norm(u,axis=1)[:,None]
v=rng.normal(size=u.shape)
v-=u*(u*v).sum(axis=1)[:,None]
v/=np.linalg.norm(v,axis=1)[:,None]
w=np.cross(u,v)
f=(u*v*w**2).sum(axis=1)
assert max(abs(f))<.5
for m in [8192,65536]:
    t,h=np.polynomial.legendre.leggauss(24)
    z=(5+5*t[:,None])**2*.001*f[None,:m]/12
    bf=h@(np.exp(loglr(z))+np.exp(loglr(-z)))/4
    out('Haar draws BF sem',m,bf.mean(),bf.std()/sqrt(m))
# SI estimates, no full ephemeris or binary simulation
a=1e-5
c=299792458.
R=384400e3
A=a*a/(96*R)
out('lunar m ratio to 1.7mm',A,A/.0017)
T=40.7e6*3.08567758149e16/c
for f in [100,1000]:
    d=3/32*(2*pi*f*a/c)**2
    delay=d*T
    L=lambda t:(ndtr((1.74+t)/.05)-ndtr((1.74+t-10)/.05))/10
    out('GW Hz speed_deficit delay LR',f,d,delay,L(delay)/L(0))
    out('GW 10s window a_max_axis m',sqrt((10-1.74)/T*32/3)*c/(2*pi*f))
f=2/(2.45*3600)
out('pulsar wave expansion parameter, static scale, GR ln L/peak',(2*pi*f*a/c)**2,(a/8.8e8)**2,-.5*((1-.999963)/.000063)**2)
cut=.01+norm.isf(.005)*.01
power=ndtr((.1-.01-cut)/.01)
out('size01_cut power valid_power',cut,power,power*binom.sf(63,80,.95))
assert power*binom.sf(63,80,.95)>.99
