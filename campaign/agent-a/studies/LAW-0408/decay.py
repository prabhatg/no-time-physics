"""Conditional on the scalar EFT. Run only after the spectrum check."""
from flow import *
from scipy.special import ndtri,ndtr,logsumexp
from scipy.stats import qmc,poisson
from scipy.optimize import brentq
from pathlib import Path

bound=2.4e34
v=.974
mp=.938272
phase=lambda m:(1-(m/mp)**2)**2
sec=6.582119569e-25/(365.25*86400)
sigma=np.linalg.norm([.015,.020,.025])
# Fierz converts g^2/(2 M^2) of chiral currents to g^2/M^2 for scalar lattice operators
factor=sec*32*pi/(mp*phase(.134977)*(4*pi)**2*(1+v*v)**2)
def life(w,mu,H,R):
    return factor*w**2*mu**4/(H*R)**2
def quant(x,p=(.025,.5,.975)):
    return ' '.join('%.5g'%y for y in np.quantile(x,p))
def tnormal(t):
    return ndtri(ndtr(-3)+(ndtr(3)-ndtr(-3))*t)
def sample(m,free,n=14):
    nL=len(m.S)+2 if free else 1
    u=qmc.Sobol(nL+5,scramble=True,seed=408).random_base2(n)
    out=[]
    for s in np.split(u,2**(n-9)):
        A=obs(ndtri(s[:,:3]))
        U,I=m.thresh(log(2)*(2*s[:,5:]-1))
        val,ok=m.solve(A,U,I)
        x,y,w=val.T
        mi=Z*exp(2*pi*x)
        mu=Z*exp(2*pi*(x+y))
        H=.159+sigma*tnormal(s[:,3])
        R=2.726*exp(.2*tnormal(s[:,4]))
        out.append(np.array([mi,mu,1/w,life(w,mu,H,R),ok]).T)
    return np.vstack(out)

alpha=ndtr(-3)
def det(N,b):
    n=int(poisson.isf(alpha,b))+1
    assert poisson.sf(n-1,b)<=alpha<poisson.sf(n-2,b)
    sens=N/(brentq(lambda a:poisson.sf(n-1,a)-.9,b,40)-b)
    return n,sens,lambda tau:poisson.sf(n-1,b+N/tau)
HK=(1.87*3.345e35*.381,1.87*.68)
n90,reach,hpower=det(*HK)
juno=(10*6.75e33*.369,.2)
dune=(400*2.71e32*.30,.4)
def exposure(tau,bg,N):
    # smallest multiplier with 90% power, optimizing the discrete event threshold
    from scipy.special import gammaincinv
    # necessary count n scales as (z_a+z_b)^2 * (b/s)^2, scan near it
    s=N/tau
    def works(n):
        return gammaincinv(n,.9)/(bg+s)<=gammaincinv(n,alpha)/bg
    lo,hi=0,1
    while not works(hi): hi*=2
    while hi>lo+1:
        mid=(hi+lo)//2
        if works(mid): hi=mid
        else: lo=mid
    return gammaincinv(hi,.9)/(bg+s),hi
def measure():
    print('W+ SD %.7f factor %.8g'%(sigma,factor))
    rnu=phase(.139570)/phase(.134977)*(1+3*v*v)/(1+v*v)**2
    rmu=(1-v*v)*v*v/(1+v*v)**2
    rk=phase(.493677)/phase(.134977)*(v*v*.0398**2+(1-v*v)*.109**2)/(.159**2*(1+v*v)**2)
    print('e nu mu K central width ratios',1,*(round(x,7) for x in [rnu,rmu,rk]))
    print('e nu mu fractions among three pions',*(round(x/(1+rnu+rmu),7) for x in (1,rnu,rmu)))
    for lab,(N,bg) in zip(['HK','DUNE','JUNO'],[HK,dune,juno]):
        n,l,_=det(N,bg)
        print(lab,'eff proton-years %.5g background %.4f threshold %d null %.5g 90%% life %.5g'%(N,bg,n,poisson.sf(n-1,bg),l))
    for name in ['3221','421']:
        m=Spec(name)
        Zs=[]
        for free in (False,True):
            S=sample(m,free)
            print(name,'free' if free else 'common','accepted',int(S[:,4].sum()),'/',len(S))
            for j in (len(S)//2,len(S)):
                mi,mu,g,tau,_=S[:j][S[:j,4]==1].T
                print(j,'tau',quant(tau),'fraction below %.7f'%(tau<bound).mean())
            for l,X in zip(['MI','MU','alphaU'],[mi,mu,g]):print(l,quant(X))
            ll=-log(10)*bound/tau
            logZ=logsumexp(ll)-log(len(ll))
            pp=np.exp(ll-logsumexp(ll))
            ess=1/(pp@pp)
            print('HK prior power %.7f median %.7f'%(hpower(tau).mean(),hpower(np.median(tau))))
            if ess>100:
                print('Z %.10f P> %.9f ESS %.1f HK post %.7f'%(exp(logZ),pp@(tau>bound),ess,pp@hpower(tau)))
                Zs.append(exp(logZ))
            else:
                print('ordinary integration unresolved ESS %.2f use rare-event analysis'%ess)
            if not free:
                for lab,(N,bg),target in [('HK',HK,1),('DUNE',dune,1/rk),('JUNO',juno,1/rk)]:
                    t=np.median(tau)*target
                    mult,count=exposure(t,bg,N)
                    print(lab,'central life %.5g 90%% exposure multiplier %.5g count %d'%(t,mult,count))
                print('seesaw mD[GeV] for .05,.0087eV',*(round(np.sqrt(np.median(mi)*q*1e-9),6) for q in [.05,.0087]))
                print('yN for mD 100 GeV, vR=MI', '%.5g'%(2e14/np.median(mi)))
        if len(Zs)==2:print('BF common/free %.9f inverse %.9f'%(Zs[0]/Zs[1],Zs[1]/Zs[0]))
if __name__=='__main__':
    assert 'spectrum passed' in Path('vacuum.log').read_text()
    measure()
