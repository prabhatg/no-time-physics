from loop import mu,sd,angle,phases
import numpy as np
from scipy.optimize import minimize,brentq
I=[0,3,5,6,7,8,9]
def diff(x):
    m=mu.copy();m[I]+=x*sd[I]
    return np.angle(phases(m)[1])+2*np.pi/3
sign=np.array([-1,-1,1,-1,1,1,1])
j=brentq(lambda x:diff(sign*x),3,4)
print('root on joint ray %.8g'%j)
r=minimize(lambda x:x@x,sign*j,constraints=dict(type='eq',fun=diff),method='SLSQP',options={'ftol':1e-10,'maxiter':300})
print('feasible pulls',*('%.4f'%a for a in r.x),'Euclidean %.6f'%np.linalg.norm(r.x))
assert abs(diff(r.x))<1e-8
from math import pi,sqrt,exp
t=5.25**2/2
print('BF upper ignoring negligible wrap %.9g'%(sqrt(2*pi)/sd[9]*exp(-t)*(1+t+t*t/2+t**3/6)))
