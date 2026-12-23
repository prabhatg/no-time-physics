"""Positive losses, signed period changes. SI. Gaussian summary tests only."""
from math import pi,sqrt,log
from scipy.integrate import quad, solve_ivp
import numpy as np
from scipy.stats import norm
Ts=4.925490947e-6
year=31557600.
c=299792458.
def gr(e): return 1+73*e**2/24+37*e**4/96
def channels(m,n,e,P):
    eta=m*n/(m+n)**2
    x=(2*pi*Ts*(m+n)/P)**(2/3)
    rate=-192*pi/5*eta*x**2.5*gr(e)/(1-e*e)**3.5
    A=5*e**2*(1+e**2/4)/(64*eta*gr(e))
    B=A*x/(1-e*e)*(1+.75*e**2)/(1+.25*e**2)
    return rate,A,B,x
def audit(e):
    # Eccentric anomaly, GM=a=n_mean=1. Time measure r dE/(2 pi)
    for k in (4,5):
        y=quad(lambda E:e**2*np.sin(E)**2/(1-e*np.cos(E))**(k+1),0,2*pi,epsabs=1e-13,epsrel=1e-12)[0]/(2*pi)
        ref=e**2/2*(1+(2*k-7)*e**2/4)/(1-e*e)**(k-.5)
        assert np.isclose(y,ref,rtol=2e-11,atol=1e-30),(e,y,ref)
def score(y,sd,a):
    return (1+a-y)/sd,((1-y)**2-(1+a-y)**2)/(2*sd**2)
def pulsar(name,m,n,e,P,y,sd):
    audit(e)
    rate,A,B,x=channels(m,n,e,P)
    print(name,'e P x leading_GR_Pdot',e,P,x,rate)
    for tag,z in [('frozen_forced_orbit',8*A),('half_cost',4*A),('calibrated_G',A),('volume',B)]:
        s,bf=score(y,sd,z)
        print(tag,'excess ratio, residual/SD, lnBF, lnBF10',z,s,bf,bf/100)
        if tag!='frozen_forced_orbit':
            print('extra Pdot, extra edot/yr',z*rate,z*rate*(1-e**2)/(3*e*P)*year)
    print('area Fisher, 95% upper amplitude (one-sided), power at 1% size',(A/sd)**2,(y-1+norm.ppf(.95)*sd)/A,norm.sf(norm.isf(.01)-A/sd))
    print('volume SD goal for 99% power at 1% size',B/(2*norm.ppf(.99)))
def inspiral(m,n,e0,f0,f1,branch,rtol):
    # secular orbit average. cycles from 2*f_orb in shared frequency band.
    def rhs(f,y):
        e=np.exp(max(-320.,y[0]))
        g,a,b,x=channels(m,n,e,2/f)
        w=[0,a,b][branch]
        # Peters de/d ln f plus extra central angular-momentum preserving channel
        k=19/18*e*(1-e*e)*(1+121*e**2/304)/gr(e)
        return [-(k/e+(1-e*e)*w/(3*e*e))/(f*(1+w)),-2/(f*g*(1+w))]
    sol=solve_ivp(rhs,[f0,f1],[log(e0),0],method='DOP853',atol=1e-13,rtol=rtol)
    assert sol.success
    return sol.y[:,-1]
if __name__=='__main__':
    pulsar('J0737',1.338185,1.248868,.087777023,.1022515592973*86400,.999963,.000063)
    pulsar('B1913',1.438,1.390,.617133,.322997*86400,.9983,.0016)
    g,a,b,x=channels(1.46,.181,3.4e-7,8.5*3600)
    print('J1738 area, volume, nominal extra 1e-15, lnLR conditional',a,b,-27.7*a,-(3.6*27.7*a+(27.7*a)**2)/(2*(3.2**2+1.7**2)))
    g,a,b,x=channels(3.986004e14/c**3/Ts,4.9028e12/c**3/Ts,.0549,27.32166*86400)
    print('Moon area, volume, extra mm/yr',a,b,2/3*g*a/(27.32166*86400)*384400e3*year*1000)
    for args in [(9,2,.145,20,100),(1e6,10,.35,.001,.002)]:
        print('forecast masses, initial e, Hz',*args)
        for k in range(3):
            p=inspiral(*args,k,1e-10)
            q=inspiral(*args,k,1e-12)
            assert np.max(abs(p-q))<2e-4
            print('branch, final ln(e), cycles',k,*q)
    # One-year toy forecast with fixed initial parameters, no fit for masses.
    for tag in [0,2]:
        def evol(t,y):
            f,e,N=y
            g,a,b,x=channels(1e6,10,e,2/f)
            w=[0,a,b][tag]
            k=19/18*e*(1-e*e)*(1+121*e**2/304)/gr(e)
            return [-.5*g*f*f*(1+w),.5*g*f*(k+(1-e*e)*w/(3*e)),f]
        sol=solve_ivp(evol,(0,year),[.001,.35,0.],method='DOP853',rtol=1e-11,atol=1e-15)
        assert sol.success
        print('one year, branch, final Hz, e, cycles',tag,*sol.y[:,-1])
    # Independent circular chirp cycle integral
    z=9*2/11**2
    q=3/(5*96/5*pi**(8/3)*z*(11*Ts)**(5/3))*(20**(-5/3)-100**(-5/3))
    check=inspiral(9,2,1e-7,20,100,0,1e-12)[1]
    print('circular analytic, numerical',q,check)
    assert abs(q-check)<1e-6
