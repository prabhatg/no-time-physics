"""Post-freeze instrument targets, no measured shots."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import chi2
from math import log,ceil,exp
p=np.array([.5,1/3,1/6]);flat=np.ones(3)/3
z=np.array([0,.51,1.,2.33])
for m,h,c in [(.33889776,.62922262,1.),(.30033476,.67940706,.68972903)]:
    R=4.18e-5/h**2
    def slope(x,u):
        r=R*np.exp(x)
        return -u*(1-u)*(1+r/(m+r)+2*np.sqrt(u)/c)
    y=solve_ivp(slope,(0,np.log1p(z[-1])),[1-R-m],t_eval=np.log1p(z),rtol=2e-11,atol=1e-13)
    w=-(1+2*np.sqrt(y.y[0])/c)/3
    print('c',c,'w',*('%.6f'%v for v in w),'sigma for 3 SD',*('%.5f'%v for v in abs(1+w)/3))
for loss,n in [(1422.10749,1602),(1582.96777,1602),(1480.14089,1601)]:
    print('nominal GOF',n,'%.7f'%chi2.sf(loss,n))
for a,b in [(p,flat),(flat,p)]:
    print('expected log ratio per decoded observation %.8f'%(a@np.log(a/b)))
l=log(3);H=-p@np.log(p)
d=3-(l+H)/(2*l)
print('CMI d_same eta*d2 %.8f %.8f'%(d,l*d))
for j in [1,2]:
    k=np.log(p[0]/p[j])
    print('transfer',j,'d(distance)/dt %.8f curvature %.4f'%(-k/(2*l),-1/p[0]-1/p[j]))
print('successful shots for error .005 in two means',ceil(log(4/.05)/(2*.005**2)))
print('odds vs sat, free',*('%.5g'%exp(x) for x in [80.42155,32.00205]))
