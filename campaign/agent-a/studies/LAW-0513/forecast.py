"""Locked classes. Units km/s/Mpc. Uncertainties are input to marginal checks."""
from math import log,sqrt,exp,hypot
import numpy as np
from scipy.special import digamma,polygamma
from scipy.stats import norm
from scipy.integrate import quad
from scipy.optimize import brentq
from pathlib import Path
# label, observation, SE, uses log-candle idealization
rows=[
 ('adjusted-ladder',72.30,.57,1),('adjusted-SHF',69.52,.42,0),
 ('local-LCDM',67.61,.96,0),('pure-local',71.03,.69,0),('CMB-SHF',69.07,.44,0),
 ('CMB',67.24,.35,0),('DESI-BBN',68.51,.58,0),
 ('LDN',73.499,.809,1),('no-Cepheid',72.509,1.296,1),
 ('no-Ia',73.434,1.795,1),('no-TRGB-SBF',73.526,.878,1),
 ('naive-ladder',72.73,.39,1),('naive-SHF',69.37,.34,0)]
def b(r):return log(r)-digamma(r)
m=exp(b(6)/2)
crit=norm.isf(.025/128)
def power(z):return norm.sf(crit-abs(z))+norm.cdf(-crit-abs(z))
def z90(d):return abs(d)/(crit+norm.ppf(.9))
def score(label,o,e,h,s,reference):
    sd=hypot(e,s)
    z=(o-h)/sd
    vals=[o,e,h,s,z,-.5*z*z,power(z),z90(o-h),power((h-reference)/sd)]
    print(label,*('%.8g'%x for x in vals))
def rate(B,S,M=.2975,Z=.0086):
    h=100*sqrt(6*B/M)
    return h,h*.5*hypot(S/B,Z/M)
def run():
    print('two sided threshold %.8f'%crit)
    print('density rate primary, empirical and updated BBN')
    print('row obs err pred predSE z logLvsSat powerAtResidual SE90 powerVsCommon')
    for name,B,S in [('primary',.02166,hypot(.00015,.00011)),
                     ('empirical',.02235,hypot(.00016,.00033)),
                     ('2024',.02218,.00055)]:
        h,s=rate(B,S)
        print(name,'H %.9g %.9g ladder %.9g %.9g'%(h,s,h*m,s*m))
        for label,o,e,t in rows:
            if name=='primary' or label.startswith('adjusted'):
                score(label,o,e,h*m**t,s*m**t,h)
    h,s=rate(.02166,hypot(.00015,.00011))
    print('massive-neutrino-stress H %.8g'%(100*sqrt((6*.02166+.06/93.14)/.2975)))
    print('required dm/b for adjusted SHF %.8g'%(.2975*.6952**2/.02166-1))
    print('pair (profile common scale): ratio z logLvsSat powerAtResidual SE90 powerVsUnity')
    for f in [1.,m,m**.93095554,72.3/69.52]:
        e=hypot(.57,f*.42)
        z=(72.30-69.52*f)/e
        print(' '.join('%.9g'%x for x in (f,z,-.5*z*z,power(z),z90(z*e),power((f-1)*69.52/e))))
    for f in [1.,m]:
        for rho in [-1,0,1]:
            z=(72.30-f*69.52)/sqrt(.57**2+(f*.42)**2-2*rho*.57*.42*f)
            print('ratio %.7g rho %d z %.7g'%(f,rho,z))
    print('two independent diagnostics with shared H calibration integrated once')
    for f in [1.,m]:
        u=np.array([f,1])
        C=np.diag(np.square([.57,.42]))+s*s*np.outer(u,u)
        r=np.array([72.30,69.52])-h*u
        q=r@np.linalg.solve(C,r)
        print('ratio %.9g Q %.7g logL %.7g'%(f,q,-.5*(q+np.linalg.slogdet(C)[1]+2*log(2*np.pi))))
    # Planck 2018 VI Table 2. Fixed ratio test without dividing by noisy baryon density.
    print('dark to baryon %.8g'%(.1200/.02237))
    for rho in [-1,0,1]:
        v=sqrt(.0012**2+(5*.00015)**2-2*rho*.0012*5*.00015)
        score('dark-rho%d'%rho,.1200,v,5*.02237,0,.1200)
    # independent integral evaluation
    f=lambda x:exp(6*log(6)+5*log(x)-6*x)/120
    g=quad(lambda x:f(x)*log(x),0,np.inf,epsabs=1e-12)[0]
    assert abs(g+b(6))<1e-11
    print('mu and scatter verification %.10g %.10g'%(-g,2.5/log(10)*sqrt(polygamma(1,6))))
    # Fixed geometry for finite-distance stress
    eq=299792.458/100*sqrt(4.18e-5/2)/(6*.02166)
    print('equality scale Mpc %.8f'%eq)
    def dist(z):
        return 299792.458/h*quad(lambda x:1/sqrt(.2975*(1+x)**3+.7025),0,z)[0]
    for z in [.01,.023,.035,.05,.10,.15]:
        k=1+int(dist(z)/eq)
        print('z %.4f D %.6f blocks %d ratio %.8f'%(z,dist(z),k,exp((b(6)-b(6*k))/2)))
    for n in [1,2,3,4]:
        print('jump',n,'%.8f'%brentq(lambda x:dist(x)-n*eq,0,1),'delta mag %.8g'%(2.5/log(10)*(b(6*n)-b(6*n+6))))
    print('field 1 %.9f SE90 %.8f'%(1+.1*(2-4*np.sin(np.pi/16)**2),z90(.1*(2-4*np.sin(np.pi/16)**2))))
if __name__=='__main__':run()
