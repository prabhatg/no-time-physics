"""Single attractive Yukawa benchmark. Independently reconstruct ring masses."""
import numpy as np
from math import exp, pi, sqrt, log, erf
from scipy.integrate import quad
from scipy.optimize import brentq
# Lee 2020, Table 11.4. lambda [micrometers], fit, sigma, absolute 95, positive contour.
data=np.array([
    (22,5.91,3.83,12.4,15.4),(25,3.03,2,6.4,7.9),
    (28,1.75,1.17,3.73,4.51),(32,.963,.661,2.08,2.56),
    (35,.663,.464,1.45,1.77),(40,.394,.286,.877,1.06),
    (45,.257,.194,.585,.699),(50,.179,.142,.419,.494),
    (100,.021,.0326,.0766,.0813)])
cdf=lambda x:(1+erf(x/sqrt(2)))/2
for l,m,d,h,p in data:
    test=brentq(lambda x:cdf((x-m)/d)-cdf((-x-m)/d)-erf(sqrt(2)),0,50)
    print("table2sigma",int(l),"%.6g %.6g"%(h,test))
    assert abs(test/h-1)<.006
def interp(l,i):
    assert data[0,0]<=l<=data[-1,0]
    return exp(np.interp(log(l),np.log(data[:,0]),np.log(data[:,i])))
print('um |alpha|95 +alphaContour beta95_abs fixedRangePower_alpha1')
for l in (24.8,31,38.6,40,50,100):
    h=interp(l,3);d=interp(l,2)
    power=cdf(1/d-1.96)+cdf(-1/d-1.96)
    print(l,*('%.6g'%x for x in (h,interp(l,4),sqrt(h/2),power)))
print('crossing abs95, positiveContour',*('%.6g'%brentq(lambda x:interp(x,i)-1,35,45) for i in (3,4)))
G=6.67430e-11;rho=19300.;R=.5e-3;S=1e-3;arm=.02;d=R+S+52e-6
M=lambda x:4*pi*rho*x**3/3
def factor(x):
    return 1.5*(x-1+(x+1)*exp(-2*x))/x**3
def force(r,l):
    return G*M(R)*M(S)/r**2*factor(R/l)*factor(S/l)*(1+r/l)*exp(-(r-R-S)/l)
print('detector_kg source_kg Newton_near_N',*('%.8g'%x for x in (M(R),M(S),G*M(R)*M(S)/d**2)))
print('um near_N total_torque_Nm fracNewton_near')
for L in (24.8,31,38.6,50,100):
    l=L*1e-6
    for a in (R/l,S/l):
        # Radial integral of the angularly averaged exterior potential
        sf=quad(lambda u:1.5*u/a*(exp(a*(u-1))-exp(-a*(1+u))),0,1)[0]
        assert abs(sf/factor(a)-1)<1e-9
    D=np.hypot(2*arm,d)
    F=force(d,l);tau=2*arm*(F-d/D*force(D,l))
    assert 0<=d/D*force(D,l)/F<1e-160
    print(L,*('%.7g'%x for x in (F,tau,F*d*d/(G*M(R)*M(S)))))
hc=.1973269804 # eV um
rhoL=2.518604614e-11
print('unit-strength lower mass meV %.8g, necessary F upper %.8g'%(1000*hc/38.6,rhoL*(pi*38.6/hc)**4))
print('n trial lambda_um m_meV allowedAbsolute acceptedPositiveContour')
for n in (3,4,5,8,12):
    rng=np.random.default_rng(35400+n)
    vals=[]
    for j in range(-1,16):
        if j==-1:r=w=np.ones(n)
        else:
            k,w=np.exp(rng.uniform(-1,1,(2,n)))
            r=1/k;r/=r.mean();w/=w.mean()
        def eig(sign):
            D=np.roll(np.eye(n),-1,axis=0)-np.eye(n);D[-1,0]=sign
            return np.linalg.svd(D/np.sqrt(r[:,None]*w[None,:]),compute_uv=False)
        b=eig(-1);f=eig(1)[:-1]
        fun=lambda a:sum(2*a**4*np.log(a))
        diff=(fun(b)-fun(f))/(16*pi*pi)
        assert diff>0
        l=hc*(diff/rhoL)**.25/min(b)
        assert l>24.78
        vals.append(l)
        print(n,j,'%.7g %.7g'%(l,1000*hc/l),int(l<38.6),int(interp(l,4)>1))
    L=np.array(vals[1:])
    print('summary',n,'uniform min max pass_disordered %.7g %.7g %.7g'%(vals[0],min(L),max(L)),sum(L<38.6))
