from math import sqrt, pi, exp
from scipy.special import ndtr
from scipy.integrate import quad
from scipy.stats import norm
import numpy as np
def row(name,*v):
    print(name,*(f'{x:.9g}' for x in v))
p=.75
w=np.array([1.])
for i in range(32):
    w=np.convolve(w,[p,1-p])
k=np.arange(32,65)
row('ticks sum first mean var',sum(w),w[0],k@w,((k-40)**2)@w)
for a in [.2,.1,.05,.025]:
    # D(m u) - m D u vs u D m at x=0, m=sin x, u=cos x
    row('Leibniz',a,np.sin(a)*(np.cos(a)-1)/a)
for r in [1, .5]:
    J=quad(lambda x:x*(1 if r==1 else 1-x*x),0,1)[0]/(4*pi**2)
    row('tadpole J dc',J,-J/2)
c=299792458
pc=3.08567758149e16
h=4.613874e-44
T=400e6*pc/c
b=6**1.5/(8*sqrt(2)*pi)
lo,hi=2*pi*30,2*pi*350
dn=4*b/pi*sqrt(h)*(sqrt(hi)-sqrt(lo))
row('band n delay',dn,dn*T)
A=sqrt(2)*b*T*sqrt(h)
tau=.1/(1.5*hi)
row('loophole A tau gain',A,tau,exp(-A/tau**1.5))
row('axis EQG GeV',sqrt(12)*1.973269804e-16/3.3881458981e-35)
def burst(label,t,D,s,U,W):
    # lag-marginal density and free-model density (finite prior)
    T=D*pc/c
    def J(y):
        return y*ndtr(y/s)+s*norm.pdf(y/s)
    H=W*T
    p0=(ndtr(t/s)-ndtr((t-U)/s))/U
    p1=(J(t+H)-J(t-H)-J(t+H-U)+J(t-H-U))/(2*H*U)
    assert abs(p1*2*H - max(0,min(U,t+H)-max(0,t-H))/U)<1e-10
    # two disjoint edges up to exponentially small terms
    assert U>40*s
    I=2*T**2/(U*s)*quad(lambda x:norm.pdf(x)**2/ndtr(x),-20,20)[0]
    row(label+' U lo hi p0 p1 BF I',U,(t-U)/T,t/T,p0,p1,p0/p1,I)
for j in [1,2]:
    burst('GW',1.74,40.7e6,.05,10*j,1e-12)
    burst('SN',11005,51400,60,43200*j,1e-8)
def gaussian(name,x,s,W):
    z=x/s
    p0=norm.pdf(z)/s
    p1=(ndtr((W-x)/s)-ndtr((-W-x)/s))/(2*W)
    row(name+' z p0 p1 BF I',z,p0,p1,p0/p1,1/s**2)
    if W==1:
        row('ln L(zero current)/L(GR)',(z*z-((x+1)/s)**2)/2)
for name,x,s in [('cavity',9.2e-19,10.7e-19/1.96),('clock',3.8e-21,9.7e-21),('neutron',-1.2e-29,1.4e-29)]:
    gaussian(name,x,s,100*s)
gaussian('GPB',37.2/39.2-1,7.2/39.2,1)
for s in [.02,.1]:
    gaussian('SLR',.991-1,s,1)
row('1pct one-sided 99pct power shift in SD',2*norm.ppf(.99))
