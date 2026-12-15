"""Ideal static response, assuming the particle energy of the flat face transfer."""
from math import pi, sqrt, asinh, log, ceil
import csv
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp, quad

def critical(tol,end):
    def slope(s):
        # zero-energy s wave in x=m_D r, u(0)=0, u'(0)=1
        c=2/s
        a=1.e-7
        u0=[a-.5*c*a*a,1-c*a]
        sol=solve_ivp(lambda x,y:(y[1],-c*np.exp(-x)*y[0]/x),
                    (a,end),u0,method="DOP853",rtol=tol,atol=tol/10)
        assert sol.success
        return sol.y[1,-1]
    return brentq(slope,1.,1.25,xtol=1.e-12)
root=critical(2.e-12,45)
prior=critical(1.e-9,30)
upper=sqrt(8*log(2)-4)
assert abs(root-prior)<1.e-7 and abs(root-1.1906122105)<1.e-5 and abs(root-1.19061242106)<1.e-9 and 1<root<upper
print('screening threshold %.10f refinement %.5g analytic bounds 1..%.8f'%(root,abs(prior-root),upper))
def setup(m,n):
    y,w=roots_legendre(n)
    u=(y+1)/2
    M=2*asinh(m)
    width=np.arcsinh(pi/M)
    w=w*M*width/(2*pi)*np.cosh(width*u)
    a=2/3*np.sin(.5*M*np.sinh(width*u))**2
    i,j,k=np.ix_(a,a,a)
    diff=i+(1-i)*(j+(1-j)*k)
    M=2*asinh(m)
    E=2*np.arcsinh(np.sqrt((m*m+1.5*diff)/(1-diff)))
    weights=w[:,None,None]*w[None,:,None]*w[None,None,:]
    e=(E/M).ravel()
    W=weights.ravel()*64*pi/M**3
    def shape(x):
        f=np.exp(-x*e)
        return x*np.dot(W,f/(1-f)**2)
    return shape

def continuum(x):
    # integrate physical |k|/M on infinite volume
    return (32/pi)*x*quad(lambda r:r*r*np.exp(-x*sqrt(1+r*r))/(1-np.exp(-x*sqrt(1+r*r)))**2,
                         0,np.inf,epsabs=1.e-20,epsrel=1.e-11)[0]
def windows(f):
    out={}
    for j in range(3,9):
        out[2**j]=[brentq(lambda x:2**j*f(x)-cut**2,.4,60.,xtol=1e-11)
                   for cut in (upper,root,1.,.005)]
    return out
masses=(.1,.05,.025,.0125)
alpha=(1/32,1/16,1/8)
Nset=(1,2,4,8)
c0=windows(continuum)
print('continuum N/alpha, M*period at exclusion, Jost crossing, guaranteed survival, guaranteed <1% loss')
for j in c0:print(j,*('%.8g'%a for a in c0[j]))
with open('thermal.csv','w') as output:
    emit=csv.writer(output,lineterminator='\n')
    emit.writerow('m M alpha N s16 s64 s256 s1024 T_exclusion T_critical T_survive T_preserve x_crit x_safe'.split())
    for m in masses:
        M=2*asinh(m)
        a=setup(m,24); b=setup(m,38)
        W=windows(b)
        Z=windows(a)
        err=max(abs(x/y-1) for j in W for x,y in zip(Z[j],W[j]))
        print('m',m,'refinement %.7g'%err)
        assert err<1e-5
        for al in alpha:
            for N in Nset:
                r=N/al
                s=[sqrt(r*b(t*M)) for t in [16,64,256,1024]]
                t=[int(ceil(x/M)) for x in W[r]]
                print('  ',al,N,'s16 %.7g'%s[0],'first integer periods',*t)
                emit.writerow([m,'%.10g'%M,al,N,*('%.10g'%v for v in s),*t,
                               '%.10g'%W[r][1],'%.10g'%W[r][-1]])
