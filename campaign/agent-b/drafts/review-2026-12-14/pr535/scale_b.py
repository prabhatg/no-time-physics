# Agent B: A's own LAW-0248 double-well exit, U=u^2(1-q^2)^2 with A's friction g=y^2 q^2 sqrt6 u/(8pi), y=2,
# repeated at lower inflation scales u=H_inf/m. Question: does the free scalaron amplitude fall like exp(-c/u)?
# Equations exactly as A's dynamics.md (no bath trace, bath traceless here); start q0=1e-4 on the growing branch.
import numpy as np
from scipy.integrate import solve_ivp
def run(u,q0=1e-4):
    def hub(r,y,V): return (np.sqrt(V*V+(1+y)*(4*r+y*y))-V)/(2*(1+y))
    def f(x,z):
        Y,V,q,l,b=z; g=4*q*q*np.sqrt(6)*u/(8*np.pi)
        U=u*u*(1-q*q)**2; K=2*l*l/3; h=hub(b+K+U,Y,V)
        return [V,4*U-2*K-Y-3*h*V,l,3*u*u*q*(1-q*q)-(3*h+g)*l,2*g*K-4*h*b]
    l0=u*q0*(np.sqrt(21)-3)/2; gend=4*np.sqrt(6)*u/(8*np.pi)
    xend=np.log(1/q0)/(0.79*u)+40/gend+200
    s=solve_ivp(f,(0,xend),[4*u*u,0,q0,l0,0],rtol=1e-10,atol=1e-22,method='DOP853',max_step=0.5)
    Y,V,q,l,b=s.y[:,-1]; U=u*u*(1-q*q)**2; K=2*l*l/3; h=hub(b+K+U,Y,V)
    p=Y-(4*U-2*K); amp=np.sqrt(p*p+V*V/(1+Y))
    return amp*(1/(2*h))**0.75,(K+U)/b
print("u=H_inf/m   comoving free amplitude   field/bath at end   (all of the dark matter ~1.2e-6)")
for u in (0.107,0.07,0.05,0.035,0.025):
    a,r=run(u); print("  %.3f       %.2e              %.1e"%(u,a,r),flush=True)
