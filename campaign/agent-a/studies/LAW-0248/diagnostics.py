from flow import *
from scipy.special import gamma
from scipy.optimize import brentq
import csv
def out(*a): print(*[x if isinstance(x,str) else '%.10g'%x for x in a])
data=np.loadtxt('scan.log',skiprows=1,dtype=str)
results={v[0]:v[1:].astype(float) for v in data}
a=results['fixed']
x,l,b,N,T,r=np.loadtxt('path.csv',delimiter=',',usecols=[0,2,3,6,7,8]).T
C=3*(M*5e-12)**2
# Match pivot to the frozen entropy ledger, as a hypothetical cosmology.
lns=a[14]*3
s0=3.91*2*pi**2/45*(2.348e-13)**3
k=.05*1.973269804e-16/3.0856775814913673e22
Nstar=(lns-log(s0))/3-log(H0/k)
lam=(sqrt(21)-3)/2
phi=2*M*1e-16*exp(lam*Nstar)
As=(2**lam*gamma(1.5+lam)/gamma(1.5)*H0/(2*pi*lam*phi))**2
out('Npivot Ntoexit phiGeV As effective_r',Nstar,a[6]-Nstar,phi,As,9.3033e-63/As)
for step in [.001,.0005]:
    d=results['mod'+str(step)]
    e=results['mod-'+str(step)]
    n=(d[14]-e[14])/(2*step)
    c=log(d[13]/e[13])/(2*step)
    z=-log(d[12]/e[12])/(2*step)
    R=c/n
    out('dlogG dN dlogC dlogB_at_fixed_Y131 S/zeta beta max_fraction_if_same_tilt',step,n,c,z,R,R*R/(1+R*R),sqrt(.00095/.99905)/abs(R))
    out('Gaussian_log_rate_only_fNL',5/6*(d[14]+e[14]-2*a[14])/step**2/n**2)
# Independent synthetic sphaleron relaxation. Comoving B normalized by final entropy.
Tfn,Lfn,Sfn=CubicSpline(x,T),CubicSpline(x,l),CubicSpline(x,r)
at=lambda t:brentq(lambda z:Tfn(z)-t,490,600)
for stop in [130.,125.,120.]:
    for shift in [-1.9,0.,1.9]:
        for step in [.04,.02]:
            low,high=at(155.),at(stop)
            def rates(t):
                temp=Tfn(t)
                mu=2*5e-12*Lfn(t)
                eq=mu/temp*Sfn(t)*15/(4*pi*pi*100)
                wash=19.5*temp*exp(.83*temp-147.7+shift)/5e-12
                return wash,eq
            # exponential midpoint, uncharged initial state
            points=np.linspace(low,high,int((high-low)/step)+2)
            y=depth=0.
            for t,u in zip(points[:-1],points[1:]):
                w,eq=rates(.5*(t+u))
                depth+=w*(u-t)
                y+=-np.expm1(-w*(u-t))*(eq-y)
            out('relax stop log_shift dx depth YB f_needed_signed_GeV',stop,shift,step,depth,y,y*M/8.7e-11)
rho=np.loadtxt('lee.csv',delimiter=',',skiprows=1)
for m in [4,5,6]:
    length=197.3269804/m
    K=exp(np.interp(log(length),np.log(rho[:,0]),np.log(rho[:,-1])))
    out('m range_um abs95 gap',m,length,K,K*3)
out('S_final/S_EW_heating',exp(lns-next(float(d['lnS']) for d in csv.DictReader(open('events.csv')) if d['name']=='fixed' and d['event']=='170.0_0')))
out('weak freezeout proxies critical_T_MeV n_p_freeze_ratio')
for R in [0.,.74683]:
    t=brentq(lambda y:(y/.8)**6-(1+R*5/y),.5,2.)
    out(R,t,exp(-1.293/t))
# Conditional Gaussian compression. Never treat these large extrapolations as tail probabilities.
for name,row in results.items():
    out(name,'cold_logL_proxy',-.5*((row[13]-1)/.01)**2)
out('CMB_logAs_logL_proxy',-.5*(log(As/2.1e-9)/.014)**2)
