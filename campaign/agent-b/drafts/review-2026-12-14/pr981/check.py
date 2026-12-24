import numpy as np
from scipy.optimize import minimize_scalar
f=lambda L:(1+L)**4.5/(12*L**2)
r=minimize_scalar(f,bounds=(0.01,10),method='bounded'); print("bound min L=%.6f value=%.8f ; closed form (9/5)^4.5/(12*.64)=%.8f"%(r.x,r.fun,(1.8)**4.5/(12*0.64)))
F1=lambda x:((1+x)**4.5+max(x-1,0)**4.5)/(2*x**2.5)
r=minimize_scalar(lambda x:F1(x)/6,bounds=(0.05,20),method='bounded'); print("equal fronts min F1/6=%.8f at x=%.7f (A 1.83394758 at 1.2488733)"%(r.fun,r.x))
Fm=lambda x:0.5*sum((1-s*x)**2*max(1+s/x,0)**2.5 for s in (1,-1)); print("r=-1 at x=1:",Fm(1.0), " near: x=0.9",Fm(0.9)/6," x=1.1",Fm(1.1)/6)
# scalar 1/6: for pure STF quadrupole: scalar 2||T||^2/60 vs GR ||T||^2/5 -> ratio 1/6
print("scalar/GR STF:", (2/60)/(1/5))
# group velocity GW170817 cut: v/c=2sqrt(x(x+1))/(2x+1); need 1-v/c <= 3e-15
from mpmath import mp,mpf,sqrt,findroot
mp.dps=40
g=lambda x:1-2*sqrt(x*(x+1))/(2*x+1)-mpf('3e-15')
print("x cut lower branch:",findroot(g,6.45e6), " approx 1/sqrt(8*3e-15)=",1/np.sqrt(8*3e-15))
