import bubble as b
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np
def f(z):
    return -quad(lambda t:np.log1p(-z*z*t*(1-t)),0,1,epsabs=1e-13)[0]
rstar=brentq(lambda z:f(z)-.5,1,1.99)
print('continuum target M/E0 %.11f Z/E0² %.10f'%(rstar,np.pi**2/quad(lambda t:t*(1-t)/(1-rstar*rstar*t*(1-t)),0,1)[0]))
def comp(n):
    b.setup(n)
    out=[]
    for m in b.masses:
        B=b.bubble(b.pair(m,0,1),0)
        g=1/(B+b.kap)
        I,J=b.integrals(m)
        r=m*m-2*g*I
        V0=2*J-(m*m-r)**2/(2*g)
        A,D=b.integrals(0)
        def cond(x):
            L,R=b.integrals(np.sqrt(2*x))
            return (x-r)/g-A-L,x*x/g+D+R-(x-r)**2/(2*g)-V0,(x+r)/g+2*L
        for x in (.1,.3,1,2):
            a,y,s=cond(x)
            out.append([m,r,g,x,a,y,s])
        # a fixed-split competitor suffices to disprove global dominance
        print('preempted',n,m,any(v[4]>0 and v[5]<0 for v in out[-4:]))
    return np.array(out)
low=comp(30)
high=comp(48)
print('m bareMassSquared g x condensate excessFreeEnergy derivative')
np.savetxt(__import__('sys').stdout,high,fmt='%.9g')
print('max refinement %.3g'%np.max(abs(low-high)))
