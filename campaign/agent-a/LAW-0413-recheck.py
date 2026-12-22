import numpy as np
from scipy.special import roots_genlaguerre, gamma
from scipy.stats import poisson
from numpy.polynomial.laguerre import laggauss
BF=1.
for n,b,d in [(28,4.92,.55),(6,.99,.11)]:
    k=(b/d)**2
    X,w=roots_genlaguerre(96,k-1)
    x=X*d*d/b
    w=w/gamma(k)
    y,v=laggauss(96)
    B=w@poisson.pmf(n,x[:,None]+b*y[None,:])@v/(w@poisson.pmf(n,x))
    print(n,'gamma + exp quadrature',B,'null upper tail', w@poisson.sf(n-1,x))
    BF*=B
print(BF)
assert abs(BF/1.1306459e10-1)<1e-7
# independent geometric computation with nearly singular determinant via multiprecision
from mpmath import mp
mp.dps=95
def q(x,y,t):
    p=mp.exp(-t*x)
    u=mp.exp(-t*y)
    v=mp.exp(-t)
    return 27*mp.det(mp.matrix([[1,p,u],[p,1,v],[u,v,1]]))/(3-p*p-u*u-v*v)**3
out=[]
for z in ['1e-6','.05','.20','.50']:
    for h in ['0','1e-10','1e-2','.3']:
        a=mp.mpf(z);b=mp.mpf(h)
        x=a*a+b*b;y=(1-a)**2+b*b
        if max(x,y)>1:continue
        for i in ['1e-6','.0008','.008']:
            t=mp.mpf(i)
            for j in ['.010','.070','.07499']:
                s=mp.mpf(j)
                r=q(x,y,s)/q(x,y,t)
                assert r<mp.exp(4*s)/(1-s)**3
                out.append(r)
print(len(out),'ratios and largest',float(max(out)))
