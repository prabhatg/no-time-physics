import sympy as s
import numpy as np
from scipy.special import roots_legendre,gamma
from math import pi,sqrt
R,t,x,z=s.symbols('R t x z')
a,b,d=R-z,t-z,R+x
lens=s.pi*(a+b-d)**2*(d*d+2*d*(a+b)-3*(a-b)**2)/(12*d)
C=s.integrate(s.cancel(lens*d),(z,0,(t-x)/2))
print('allowed times d',s.factor(C))
print('integral d² allowed',s.factor(s.integrate(s.expand(C*d),(x,-t,t))))
fn=s.lambdify([R,t,x],C)
def calc(n,m):
    r=(3*n/(2*pi))**.25
    u,w=roots_legendre(m)
    h=1.2*(1+u)
    y=h[:,None]*u
    den=r+y
    v=pi/3*h**4
    B=fn(r,h[:,None],y)/den
    assert B.min()>-1e-12 and (B-v[:,None]).max()<1e-12
    expected=B*np.exp((n-1)*np.log1p(-B/n)+B-v[:,None])
    links=4*pi*1.2*((w*h)@(den**2*expected)@w)
    mx=4*pi/3*1.2*w@((r-h)**3*np.exp((n-1)*np.log1p(-v/n)))
    return links,mx
data=np.loadtxt('counts.dat')
mx=np.loadtxt('maxima.dat')
for n in [32768,262144]:
    i=(data[:,0]==n)&(data[:,1]==0)&(data[:,2]==0)
    for m in [40,80,160]:
        p,q=calc(n,m)
        print(n,m,'mean %.8f %.8f'%(p,q))
    for d,e in [(data[i,3],p),(mx[i],q)]:
        print('sample mean, SEM, discrepancy / SEM %.6f %.6f %.6f'%(d.mean(),d.std(ddof=1)/8,(d.mean()-e)*8/d.std(ddof=1)))
