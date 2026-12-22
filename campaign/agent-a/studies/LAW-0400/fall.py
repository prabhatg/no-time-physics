"""All differential parameters and prior widths in units of 1e-15."""
import math
from scipy.stats import norm,chi2
from scipy.optimize import brentq
import numpy as np
from flint import arb,ctx
ctx.prec=128
y=np.array([-1.5,30.,-38.])
s=np.array([math.hypot(2.3,1.5),180.,71.])
z=norm.isf(.025)
def power(d):
    return norm.sf(z-d)+norm.cdf(-z-d)
def bf(obs,se,t):
    r=(t/se)**2
    return np.sqrt(1+r)*np.exp(-.5*(obs/se)**2*r/(1+r))
if __name__=='__main__':
    d=brentq(lambda x: power(x)-.9,1,6)
    print("Conservative sensitivity first, then Table 6 and sensitivity in last two blocks")
    print('native 1e-15   y sigma 95lo hi simultaneousLo hi d90 P(1e-15) P(1e-14) P(10sigma)')
    for lab,i,j in zip(['TiPt','BeTi','ESM'],y,s):
        b=norm.isf(.025/3)*j
        print(lab,*('%.8g'%v for v in (i,j,i-z*j,i+z*j,i-b,i+b,d*j,power(1/j),power(10/j),power(10))))
    test=sum((y/s)**2)
    print('chi2(3) %.8f p %.8f'%(test,chi2.sf(test,3)))
    for t in [1,100,1000]:
        b=bf(y,s,t)
        print('width',t,'BF zero/free',*('%.8g'%v for v in [*b,b.prod()]))
        # Independently enclose the joint BF at exact tabular inputs.
        a=arb(1)
        for x,v in zip(['-1.5','30','-38'],['7.54','32400','5041']):
            r=t*t/arb(v)
            a*=(1+r).sqrt()*(-arb(x)**2*r/(2*arb(v)*(1+r))).exp()
        assert a.rad()<1e-25 and abs(float(a)/b.prod()-1)<1e-12
    for c in [.005922/.003701,.007601/.002984,.009332/.002285]:
        q=np.array([1.,c])
        e=1/np.linalg.norm(q/s[:2])
        h=(y[:2]@ (q/s[:2]**2))*e**2
        print('shape c, A, sigma, lo hi, BF0 at widths 1 100 1000',*('%.8g'%v for v in
            [c,h,e,h-z*e,h+z*e,*bf(h,e,np.array([1,100,1000]))]))
    print('counterfactual chi2 %.6g'%sum(((y[:2]-1e15*np.array([.002984,.007601]))/s[:2])**2))
    proxy=(246/2.435e18)**2/6
    print('xi v^2/M^2 %.6g, range(m) %.6g'%(proxy,1.97327e-16/125))
    for f in [1.,1e-6,(246/2.435e18)**2]:
        print('conditional |delta xi| at |CF| %.6g'%f,*('%.6g'%v for v in ((abs(y)+z*s)*1e-15/f)))
    pi=arb.pi()
    assert 75<24*pi<76
    for w in [-3,1,13,75,76]:
        print('W',w,'percent %.8f'%float(100*w/(24*pi)), 'cutoff multiplier',
              '%.8f'%float((24*pi/w).sqrt()) if w>0 else 'impossible')
    print('calibration-independent W13 vs W1 shares ratio %.1f'%(13./1.))
    for mult in [1/3,1]:
        # Table 6, col. 3 names uncertainty, distinct from rejection filter.
        ss=s.copy()
        ss[-1]*=mult
        print("conditional ESM", *("%.6g"%((abs(y[-1])+z*ss[-1])*1e-15/f) for f in [1,1e-6,(246/2.435e18)**2]))
        x=sum((y/ss)**2)
        print('LLR sigma, endpoints, simultaneous, d90, pow1 pow10',*('%.8f'%v for v in
            [ss[-1],*(y[-1]+np.array([-1,1])*z*ss[-1]),*(y[-1]+np.array([-1,1])*norm.isf(.025/3)*ss[-1]),d*ss[-1],power(1/ss[-1]),power(10/ss[-1])]))
        print('X2 p %.8f %.8f'%(x,chi2.sf(x,3)))
        for t in [1,100,1000]:
            b=bf(y,ss,t)
            print(t,'LLR %.7f joint %.7f'%(b[-1],b.prod()))
            lunar=arb(71)/(3 if mult<1 else 1)
            score=arb(1)
            for obs,var in [(arb(-3)/2,arb(754)/100),(30,arb(180)**2),(-38,lunar**2)]:
                score*=((var+t*t)/var).sqrt()*(obs**2/2*(1/(var+t*t)-1/var)).exp()
            assert score.rad()<1e-25 and abs(float(score)/b.prod()-1)<1e-12
