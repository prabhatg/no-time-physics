"""Finite-n count-clock RMS and smallest-diamond boundary obstruction."""
import numpy as np
from scipy.stats import binom
from scipy.integrate import quad
from meters import mark,truth
def lens(d,M):
    x=truth(M)
    a,b=(M[:,0]**2-(M[:,1:]**2).sum(1))/4
    # Positive small root of z² - (a+b+x²) z + ab=0.
    p=a+b+x*x
    z=2*a*b/(p+np.sqrt(p*p-4*a*b))
    if d==2:return z
    c=z*z*(z*z-2*z*(a+b)+3*a*b)/(a*b-z*z)
    # Verify independently by null-coordinate transverse area integration.
    A,B=a/z,b/z
    def arc(s):
        t=(A-s)/A
        u=B*(1-s)
        v=(A-s-u)/(A-1)
        f=lambda t:min(s*t,(A-s)*(1-t),(B-t)*(1-s))
        knots=sorted({0.,1.,*(r for r in [t,u,v] if 0<r<1)})
        return sum((y-x)*(f(x)+f(y))/2 for x,y in zip(knots,knots[1:]))
    check=quad(arc,0,1,epsabs=1e-11,points=[1-1/B,(B-1)/(B-1/A)])[0]
    assert abs(c-12*z*z*check)<1e-10
    return c
for d in [2,4]:
  for n in [128,256,512]:
    for x in [.45,.36,.25]:
        k=np.arange(n+1)
        a=(k/n)**(1/d)/x-1
        prob=binom.pmf(k,n,x**d)
        print('clock',d,n,x,'bias,RMS %.8g %.8g'%(prob@a,np.sqrt(prob@a**2)))
    for name,x,boost,bias in [('rest',.45,0,0),('move',.45,1,0),('short',.25,0,0),('shortB',.25,1,0)]+([('wide',2/3,0,0),('edge',2/3,0,2/3)] if d==4 else []):
        C=lens(d,mark(d,False,x,boost,bias))
        none=(1-2*C)**n
        both=1-2*(1-C)**n+none
        print('ruler',d,n,name,'C Pinternal Pwhole RMSfloor',*['%.8g'%a for a in [C,both,none,(1/x-1)*np.sqrt(none)]])
