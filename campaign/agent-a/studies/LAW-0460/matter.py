"""Natural units, GeV. Summary data and fixed model comparisons, no refitting."""
import numpy as np
from math import pi,sqrt,atan,degrees,log
from scipy.stats import norm,binom
from spectrum import out
# LAW-0459/profile.log m=0, physical convention from B 976
N=.93827209
Delt=1.232-N
M=N-Delt/4
hc=.1973269804
l=.5604228766393325/hc
R=.8166577474765312/hc
D=-2.749365419098087
E=M/72.9232911822936
lam=l**3/E
mu=.13957
T=1.2754
width=.1866
pipi=.1572
mA=lambda m:sqrt(2/(R**2/6+D*m/M/(4*m*m)))
out('E F lambda threshold_coefficient massless_Emax',E,sqrt(E/l),lam,lam/(60*pi),(480*pi/lam)**.25)
out('mA physical static tensor D_phys',mA(N),mA(M),sqrt(2)*T,D*N/M)
out('Fisher PDG_mass width_proxy',1/.0008**2,1/.0025**2)
def jac(fn,p,s):
    d=np.array([(fn(p+h*1e-4)-fn(p-h*1e-4))/2e-4 for h in np.diag(s)])
    return fn(p),np.linalg.norm(d),sum(abs(d))
def dip(p):
    a,b,x,y=p
    return sqrt((a+b)/(a/x**2+b/y**2))
def zz(p):
    a,b,c=p[:3]+p[3:]
    u=2*.169
    v=u*(1+4/u**2)**.25
    z=(u-v)/(u+v)
    slope=(b+2*c*z)*v/(u*(u+v)**2)
    return sqrt(-2*(a+b*z+c*z*z)/slope)
for tag,f,p,s in [('dip',dip,[.501,.510,1.262,1.477],[.027,.025,.018,.044]),
                  ('z',zz,[.271,-.648,-.089,.314,-.591,-.06],[.014,.035,.078,.013,.039,.13])]:
    y,se,mx=jac(f,np.array(p),s)
    out(tag+' mA sigma maxsigma Fisher',y,se,mx,se**-2)
    for th in [0,.15]:
        L=-.5*((np.array([mA(N),mA(M),sqrt(2)*T])-y)**2/(se**2+th**2))
        out('width lnL_phys static tensor lnBF_phys_tensor',th,*L,L[0]-L[2])
for y,se in [(-3.87,.97),(-3.35,.58),(-3.38,.35)]:
    out('D y lnL_phys static wall',y,*(-.5*((np.array([D*N/M,D,0])-y)/se)**2))
# Physical phase space with chiral-limit coupling, and single-resonance control
p2=lambda s:s/4-mu**2
sig=lambda s:2*sqrt(p2(s)/s)
gam=T*pipi/(sig(T*T)*p2(T*T)**2)
for e in [.4,.5,.6,.7,.8,.9]:
    s=e*e
    w=(e-sqrt(1.05**2-s))/(e+sqrt(1.05**2-s))
    def phase(b):
        return degrees(atan(2*p2(s)**2.5/(e*(T*T-s)*mu**2*(b[0]+w*b[1]))))
    y,se,mx=jac(phase,np.array([12.40,10.06]),[.12,.16])
    tree=lam*p2(s)**2/(60*pi)
    # independent angular quadrature
    z,wt=np.polynomial.legendre.leggauss(12)
    X=s-2*mu**2
    Y=-2*p2(s)*(1-z)-2*mu**2
    Z=-2*p2(s)*(1+z)-2*mu**2
    F2=E/l
    def A(a,b,c):return (a+mu**2)/F2+lam*(b*b+c*c-2*a*a)/4
    P=(3*z*z-1)/2
    t0=wt@(P*(3*A(X,Y,Z)+A(Y,Z,X)+A(Z,X,Y)))/(64*pi)
    t2=wt@(P*(A(Y,Z,X)+A(Z,X,Y)))/(64*pi)
    assert abs(t0-tree)+abs(2*t2+t0)<1e-12
    pred=np.degrees(np.arctan(sig(s)*np.array([tree,gam*p2(s)**2/(T*T-s)])))
    out('E CFD error max Ktree Kpole lnBF_tree_pole_at_1deg',e,y,se,mx,*pred,((pred[1]-y)**2-(pred[0]-y)**2)/(2*(1+se**2)))
a=lam*mu**4*1e4/(60*pi)
out('threshold I0 I2 combo_data sigma_ind max',a,-a/2,17.8+2*1.85,sqrt(.3**2+4*.18**2),.3+2*.18)
for width in [.66,5.,10.]:
    # Free uniform [-50,50] on the one quoted combination vs zero.
    y=21.5
    ll=-.5*(y/width)**2
    out('width logL0_peak lnBF_free_zero',width,ll,log(sqrt(2*pi)*width/100*(norm.cdf((50-y)/width)-norm.cdf((-50-y)/width)))-ll)
for tag,gap,bias,se in [('bench',.1,.01,.01),('slope',sqrt(2)*T-mA(N),.03,.06)]:
    cut=bias+norm.isf(.005)*se
    power=norm.cdf((gap-bias-cut)/se)
    valid=binom.sf(63,80,.95) if tag=='bench' else 1.
    out(tag+' gap bias se cut power adjusted',gap,bias,se,cut,power,power*valid)
    assert power*valid>.99
