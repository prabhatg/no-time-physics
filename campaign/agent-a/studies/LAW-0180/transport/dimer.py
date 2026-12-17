import numpy as np
from scipy.special import roots_legendre, gammaln
from scipy.stats import poisson
from math import sin,sinh,exp,log
from spectral import reduced

# e² sum mu < 3. truncate 35, phase expansion about t/2 to degree 1278; GL640.
assert poisson.sf(35,3)<1e-24
assert 1279*log(280)-gammaln(1280)<log(1e-20)
def values(q,t,w,mu):
    x,m=roots_legendre(q)
    f=[]
    for tau in (x+1)*t/2:
        f.append(np.dot(mu,np.exp(-1j*tau*w)-1))
    f=np.array(f)
    return [float(np.dot(m*(1-x)/2,np.exp(e*e*f).real)) for e in (0,.25,1,-1,2)]

def interval(m,r):
    return max(0,m-r-1e-10)**2,min(1,(m+r+1e-10)**2)

for tag,m,w,mu in reduced(16):
    assert max(w)<4.000000001 and sum(mu)*4<3
    for t in [.25,.5,1.,2.,4.]:
        z=.25*t
        r=sinh(z)-z
        A=values(96,t,w,mu); B=values(640,t,w,mu)
        assert max(abs(np.array(A)-B))<1e-11 and B[2]==B[3]
        for e,h in zip((0,.25,1,-1,2),B):
            assert 0<=h<=1+1e-10
            vac=exp(-m[2]*e*e)
            assert h>=vac-1e-11
            lo,hi=interval(z*np.sqrt(h),r)
            l0,h0=interval(z*np.sqrt(vac),r)
            l1,h1=interval(z*np.sqrt(max(h-vac,0)),r)
            if e==0:assert lo<=sin(z)**2<=hi and l1==0
            if e==1 and t==1:assert lo>.01 and l1>1e-5
            if e==1 and t==2:assert hi<sin(z)**2
            print(tag,t,e,'P1 %.9f total %.9f %.9f elastic %.9f %.9f excited %.9f %.9f uncharged %.9f'%(
                z*z*h,lo,hi,l0,h0,l1,h1,sin(z)**2))
        assert interval(0,0)[0]==0
