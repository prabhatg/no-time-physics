"""J-PARC systematic transfer test. Fuwa et al., 2412.19519, Table II."""
import numpy as np
from math import hypot, sqrt, log
from statistics import NormalDist
from scipy.stats import chi2
from itertools import product
# Rows 100-old, 100-new, 50-old, 50-new.
t,stat,cut,sys=np.array([[870.9,3.5,2.8,5.5],
                         [868.3,4.0,2.9,3.8],
                         [868.2,7.7,2.7,4.8],
                         [884.8,2.4,1.3,3.2]]).T
r=1/t
f=np.array([.0515,.0515,.032,.032])
g=f[2]/f[0]
a=.0125
N=NormalDist()
zcrit=N.inv_cdf(1-a/2)
def fmt(z):return ' '.join('%.8g'%x for x in np.atleast_1d(z))
def score(x,C):
    q=x@np.linalg.solve(C,x)
    p=chi2.sf(q,len(x))
    return np.array([q,p,-q/2,-.5*(q+np.linalg.slogdet(C)[1]+len(x)*log(2*np.pi))])
def cov(on,rho=0.):
    C=np.diag(stat**2+on*(cut**2+(1-rho)*sys**2))+on*rho*np.outer(sys,sys)
    return C/np.outer(t**2,t**2)
def pred(T,sT,C,b):
    # b is a length two vector mapping each high-pressure bias to low pressure
    b=np.broadcast_to(b,(2,))
    M=np.column_stack([-np.diag(b),np.eye(2)])
    q=(1-b)/T
    x=M@r-q
    K=M@C@M.T+np.outer(1-b,1-b)*(sT/T**2)**2
    return 1/(r[2:]-x),x,K
for T,sT in [(877.8,.3),(888.1,2.)]:
    print('T',T,'beta residual percent',fmt(100*(r*T-1)))
    print('fraction of nominal background',fmt((r*T-1)/f))
    for on in [0,1]:
        C=cov(on)
        print('systematics',on,'zero residual four cells',fmt(score(r-1/T,C+(sT/T**2)**2)))
        for name,b in [('transfer',g),('pressure',.5),('gain',1.),('zero',0.)]:
            y,x,K=pred(T,sT,C,b)
            print(name,'predicted_s',fmt(y),'z',fmt(x/np.sqrt(K.diagonal())),'score',fmt(score(x,K)))
        # Enumerate the extremes of both independent ratios.
        z=[]
        for b in product([.031/.054,.033/.049],repeat=2):
            y,x,K=pred(T,sT,C,b)
            z.append(score(x,K)[1])
        print('ratio corners p',fmt(z))
    for rho in [.5,1.]:
        y,x,K=pred(T,sT,cov(1,rho),g)
        print('sys correlation',rho,'score',fmt(score(x,K)))
    # Independent endpoint intervals on rate allowing arbitrary pressure coefficients.
    print('beta residual per 1000',fmt(1000*(T/t-1)))
    print('nominal equivalent correction in s',fmt(T-t))
# Free transfer inverts target from each pair, with linear error in inverse units.
J=np.column_stack([-g*np.eye(2),np.eye(2)])/(1-g)
x=J@r
K=J@cov(1)@J.T
print('extrapolated T s',fmt(1/x),'se s',fmt(np.sqrt(K.diagonal())/x**2))
d=x[0]-x[1]
print('extrapolated separation z',fmt(d/sqrt(K[0,0]+K[1,1]-2*K[0,1])))
# Two alternatives: genuine common loss versus silent post-trigger losses.
u=877.8/888.1
baseline=.95
A=.9995
visible=u*A*baseline
assert abs(visible-A*(u*baseline))<1.e-14
print('same accepted probability %.10g efficiencies %.10g %.10g'%(visible,baseline,baseline*u))
print('conditional precision target',fmt((1-u)/(zcrit+N.inv_cdf(.9))))
print('Gaussian alpha per contrast',a,'critical',fmt(zcrit))
# Exploratory rectangular bunch design; actual pulses, detector gates and neutron spectra differ.
W=.6 # m of travel while ideal .4 m bunch lies wholly in 1 m chamber
for v in [500.,800.,1200.]:
    print('v %.0f m/s plateau_us %.9g equivalent_beta_shortening_us %.9g'%(v,W/v*1.e6,(1-u)*W/v*1.e6))
d=(1-u)*W/800.
print('gate_slope_500_to_1200 %.9g'%(d*700./W))
for v in [500.,1200.]:
    print('speed',v,'constant_missing_T_s %.9g fixed_edge_T_s %.9g'%(877.8/u,877.8/(1-d*v/W)))
pred=d*700./W
print('per-speed normalized error target %.9g'%(pred/(sqrt(2)*(zcrit+N.inv_cdf(.9)))))
