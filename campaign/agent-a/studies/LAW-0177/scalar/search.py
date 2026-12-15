from scipy.integrate import quad_vec
from scipy.optimize import root
from scipy.special import kv
import numpy as np
a=np.pi/24
def fun(v):
    s=v[0]+1j*v[1]
    def kern(t):
        z=a*t**4
        return t*t*kv(1,s*t)*np.exp(-z)*(1-9*z+8*z*z-4*z**3/3)
    x=quad_vec(kern,0,7,epsabs=1e-11)[0]*4*np.pi/s-1
    return [x.real,x.imag]
for y in range(1,10):
    r=root(fun,[.2,y],tol=1e-11)
    print(y, r.success, *['%.13g'%x for x in (*r.x,*r.fun)])
    if r.success and np.linalg.norm(r.fun)<1e-9 and r.x[0]>0.0001 and np.linalg.norm(r.x)<10:
        break
