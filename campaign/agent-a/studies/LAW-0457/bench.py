"""Benchmark likelihoods, two-coupling signs and independent planning calculation."""
from math import pi,hypot,log,exp,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm
c=299792458
g=9.80665
hb=6.582119569e-16
F=g/(pi*c)*1e9
A=2*hb*g/c
kp=1/3
targets=np.array([[kp,-kp]])
print('unit nHz gap eV nHz',F,A*kp,F*kp)
def score(tag,y,s,t,mag=False):
    def lr(k):
        a=t*k/s
        b=a*y/s
        return exp(-a*a/2+(np.logaddexp(b,-b)-log(2) if mag else b))
    BF=quad(lr,-2,2)[0]/4
    print(tag,'signal, L1/L0, BFfree/0',t,lr(1),BF)
    return lr
# signed projection y_i/F, k ordering proton then neutron
r=-3.37337
xemodels=np.array([[1,0,-.2,0],[.718,.056,-.151,-.006],[.6,.026,-.145,-.008],[.546,-.004,-.083,-.0005],[.658,.02,-.181,-.006]])
def project(n,p):
    return n*(-kp)+p*kp
for n,p,m,q in xemodels:
    D=project(n,p)-r*project(m,q)
    print('Xe129 Xe131 effective k, D',project(n,p),project(m,q),D)
    xe=score('Xe',3.1,65.4,F*D/(1+.2*r),True)
print('He3 H effective k',project(.87,-.03),kp)
for n,p,m,q in [(-1/3,0,1/3,0),(-.302,-.031,.226,.107)]:
    D=project(m,q)+.369139*project(n,p)
    print('Hg199 Hg201 effective k, D',project(n,p),project(m,q),D)
    hg=score('Hg_proxy',0,9.1e-21/1.96,A*D/((1-.369139)/3))
print('Rb85 Rb87 hyperfine k with electron',0/6-5*kp/42,0/4+kp/4)
rb=score('Rb',5.8,hypot(1.7,6.6),15*A*kp/3.4e-18)
def joint(t):
    return xe(t)*rb(t)*hg(t)
print('illustrative last models joint L1/L0 and BFfree/0',joint(1),quad(joint,-2,2)[0]/4)
score('TiPt_per1e-15',-1.5,hypot(2.3,1.5),1)
score('GPB_v_zero',37.2,7.2,39.2)
# A residual sum of phases c * ln N versus zero in units of anomaly coefficient.
score('one_unit_staticEarth',0,hypot(1.1,.2),2.4e10*6.96e-10)
score('one_unit_annual_proxy',0,6.8/1.96,2.4e10*1.65e-10)
print('Earth c_max from residual budget',1e-10/6.96e-10)
# Same coupling sign convention as the Hamiltonian. Signed gyromagnetic ratios in MHz/T.
rH=-11.777/42.577
rHe=11.777/32.434
he=np.array([-.03,.87])
H=np.array([1.,0])
x129=xemodels[:,[1,0]]
x131=xemodels[:,[3,2]]
for name,u,v,ratio in [('Xe129-H',x129,H,rH),('Xe129-He',x129,he,rHe),('Xe131-H',x131,H,rH/r),
                       ('He-H',he,H,rH/rHe),('Xe129-Xe131',x129,x131,r)]:
    z=(u-ratio*v)@targets[0]*F
    print(name,'raw nHz',*np.atleast_1d(z),'min_abs_equal_noise',np.min(abs(z))/hypot(1,ratio))
B=F*np.stack((x129-rH*H,x129-rHe*he),axis=1)
# Check all five nuclear models for both generation and inference, three specified slopes.
for a in [0,.5,1,-.25,1.2754*.75,1.2754*1.5]:
    print("factor contrasts last joint likelihood",a,*(a*B[-1]@targets[0]),joint(a))
R=np.linalg.inv(B)
for sd,b in [(.03,.015),(.015,.0075)]:
    s=sd*np.linalg.norm(R,axis=2)
    bias=b*abs(R).sum(axis=2)
    Z=norm.isf(.005)
    cut=bias+Z*s
    y=B@targets[0]
    means=(R@y.T).transpose(2,0,1)*[1,-1]
    losses=norm.cdf((cut+bias-means)/s)
    low=1-np.sum(losses,axis=(1,2)).max()-.002
    print("sd bias sign lower bound cuts last",sd,b,low,*cut[-1])
    fisher=B[-1].T@B[-1]/sd**2
    v=np.array([1,-1])*1.2754/4
    print("Fisher pp pn nn conditional a",*fisher[np.triu_indices(2)],v@fisher@v)
amp=-np.max(B[:,0,:]@targets.T)
pilot=norm.cdf((amp-.1-Z*.10)/.10)-.002
print("pilot worst threshold net joint",amp,.05+Z*.1,pilot,pilot+low-1)
assert pilot+low-1>.99
for name,k,s,b in [('profile',.035,.02,.002),('pin',1/12,.04,.004),('BEC',.2,.1,.01)]:
    tail=norm.sf((k/2-b)*sqrt(64)/s)
    print(name,'one tail midpoint error',tail)
    assert tail<.001
