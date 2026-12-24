import numpy as np, sympy as sp
u=sp.symbols('u'); print("sin3u-3sinu+4sin^3u =",sp.simplify(sp.expand_trig(sp.sin(3*u))-3*sp.sin(u)+4*sp.sin(u)**3), "; at pi/6:", sp.sin(3*sp.pi/6)-3*sp.sin(sp.pi/6))
# lattice frequency conservation check for incoming 3u,-u outgoing u,u with transverse adjust (n=2: sin^2(w tau/2)=(1/4) sum sin^2(k a/2))
def ang(k):
    v=np.sin(k); return np.degrees(np.arctan2(v[1],v[0]))
print("energy-flow angle at (pi/2,pi/3): %.4f ; at half phases %.4f"%(ang(np.array([np.pi/2,np.pi/3])),ang(np.array([np.pi/4,np.pi/6]))))
# soft-theorem link: charges sin(ap)/a additive? incoming x momenta 3u,-u sum 2u; outgoing u,u sum 2u
for uu in [0.3,0.1,0.01]: print(" u=%.2f  a*Delta s = %.3e (=-4 sin^3u %.3e), relative to a*p_total=2u: %.2e"%(uu,np.sin(3*uu)-3*np.sin(uu),-4*np.sin(uu)**3,(np.sin(3*uu)-3*np.sin(uu))/(2*uu)))
