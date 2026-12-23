"""Independent units, likelihoods and planning bounds. No experimental data acquired."""
from math import pi,hypot,exp,sqrt,cosh
from scipy.stats import norm
from scipy.integrate import quad
c=299792458
g=9.80665
hb=6.582119569e-16
A=hb*g/c
F=2*g/c/(2*pi)*1e9
print('unit shift eV, unit gap nHz, half gap nHz, Earth rotation energy',A,F,F/2,hb*2*pi*11605.761e-9)
rho=-3.37337
xs=[(1,0,-.2,0),(.718,.056,-.151,-.006),(.600,.026,-.145,-.008),(.546,-.004,-.083,-.0005),(.658,.020,-.181,-.006)]
D0=1+.2*rho
def likelihood(label,y,s,coef,fold=False):
    def ratio(k):
        x=k*coef/s
        return exp(-x*x/2)*(cosh(x*y/s) if fold else exp(x*y/s))
    print(label,'k_scale,SD,LR(+.5,-.5,1),BFfree/0',y/coef,s/abs(coef),*[ratio(k) for k in [.5,-.5,1]],quad(ratio,-20,20)[0]/40)
    return ratio
def joint(label,models):
    def R(k):
        v=1
        for m in models:
            v*=m(k)
        return v
    print(label,'LR(+.5,-.5,1),BFfree/0',*[R(k) for k in [.5,-.5,1]],quad(R,-20,20)[0]/40)
print('Xe neutron 95 ceiling, Hg neutron recast, Hg naive unit transfer, Rb energy',*[x/(2*A) for x in [5.3e-22,9.1e-21,2.2e-21,3.4e-18]])
xe=[]
for n,p,m,q in xs:
    dn,dp=n-rho*m,p-rho*q
    print('Xe Dn,Dp,common k95,HeXe D',dn,dp,5.3e-22*D0/(2*A*abs(dn+dp)),n+p-.84/2.75408281)
    xe.append(likelihood('Xe_common',3.1,65.4,F*(dn+dp)/D0,True))
likelihood('Xe_last_neutron',3.1,65.4,F*dn/D0,True)
likelihood('Xe_last_proton',3.1,65.4,F*dp/D0,True)
print('Hg Schmidt coefficient, estimated central',1/3-.369139/3,.3-.369139*.3)
hg=likelihood('Hg_proxy95',0,9.1e-21/1.96,2*A)
rb=likelihood('Rb',5.8,hypot(1.7,6.6),15*2*A/3.4e-18)
solar=likelihood('solar_e_if_extended',-.62,1.30,hb*.00593/c*1e22)
sr=likelihood('Sr_gradient',.5,1.1,4*hb*c/(87*931.4941e6*6371000*9)*1e7)
for i in [0,4]:
    joint('common_Xe_Rb_Sr_'+str(i),[xe[i],rb,sr])
    joint('with_proxies_and_solar_'+str(i),[xe[i],rb,hg,solar,sr])
for label,y,s,k in [('TiPt',-1.5,hypot(2.3,1.5),1),('Sr_eta',.2,1.6,1),('GPB',37.2,7.2,39.2)]:
    print(label,'null z, alternative z, LR alt/null',y/s,(y-k)/s,exp((y*y-(y-k)**2)/(2*s*s)))
print('GPB amplitude, SD, BF U[-2,2]/0',37.2/39.2,7.2/39.2,quad(lambda x:exp((37.2**2-(37.2-39.2*x)**2)/(2*7.2**2)),-2,2)[0]/4)
D=.22
a=F*D
B=.025
sd=.65/8
z=norm.isf(.005)
T=B+z*sd
size=norm.sf((T-B)/sd)+norm.cdf((-T-B)/sd)
power=norm.sf((T-.5+B)/sd)
print('k threshold, size, min power net, Fisher nominal',T,size,power-.002,1/sd**2)
print('signal, block SD, bias, threshold nHz',*[x*a for x in [.5,.65,B,T]])
print('tilt rad 0.015 nHz, gradient mismatch T 0.015 nHz',.015/((1-1/2.75408281)*11605.761),.015e-9/11.78e6)
print('Optical midpoint, worst one-tail, power net',41/128,norm.sf((9/128-.015)*sqrt(32)/.08),norm.cdf((9/128-.015)*sqrt(32)/.08)-.002)
print('Independent XeXe hours at 100 nHz sqrt(h), 5 sigma aligned gravity', (500/(F*.5*D0/(1-rho)))**2)
assert size<.01 and power-.002>.99
