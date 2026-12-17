# Same as smooth_b.py, adding a small radiation trace eps*b (Standard Model plasma above the crossover) and varying exit smoothness.
import numpy as np
from scipy.integrate import solve_ivp
def hub(r,y,v): return (np.sqrt(v*v+(1+y)*(4*r+y*y))-v)/(2*(1+y))
def run(hinf,g,eps,wid):
    v0=hinf**2; z0=[4*v0,0.0,v0,0.0,0.0]; xc=8.0/hinf
    c=lambda x:hinf*0.5*(1+np.tanh((x-xc)/(wid/hinf)))
    def f(x,z):
        Y,V,vv,d,b=z; h=hub(vv+d+b,Y,V)
        return [V,4*vv+d+eps*b-Y-3*h*V,-c(x)*vv,-3*h*d+c(x)*vv-g*d,-4*h*b+g*d]
    s=solve_ivp(f,(0,60.0/hinf+400),z0,rtol=1e-11,atol=1e-17,method='DOP853',max_step=0.2)
    Y,V,vv,d,b=s.y[:,-1]; h=hub(vv+d+b,Y,V)
    q=Y-(4*vv+d+eps*b); amp=np.sqrt(q*q+V*V/(1+Y))
    return amp*(1/(2*h))**0.75
print("h_inf width eps  comoving free amplitude (target ~1.2e-6)")
for hinf in (0.3,0.2,0.15,0.1):
    for wid in (0.5,2.0):
        for eps in (0.0,1e-3):
            print("%.2f  %.1f  %.0e  %.2e"%(hinf,wid,eps,run(hinf,0.3*hinf,eps,wid)))
