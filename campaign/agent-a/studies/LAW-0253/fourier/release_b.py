# Agent B: scalaron relic after a vacuum-to-radiation release of width w (x = m t units).
# Densities in 3M^2m^2 units. Vacuum L(x)=u^2(1-tanh((x-x0)/w))/2 -> radiation b. Trace = 4L.
#  Y''+3hY'+Y = 4L,  (1+Y)h^2 + hY' = L + b + Y^2/4 (positive root),  b' = -L' - 4hb, N' = h.
# Cold action: Z = Y^2+V^2+3hYV-Y^3/2 (A's invariant, valid once trace ~ 0), times e^{3N}.
# Relic per entropy: rho_c/s = (3M^2m^2 Z/4)/(s);  s from radiation: s = (4/3) rho_r/T, T from g=106.75.
import numpy as np, sys
from scipy.integrate import solve_ivp
M=2.435e18; m=5e-12; G=1500.; A=G**4; g=106.75
u=np.sqrt(A/(3*M**2*m**2)); C=3*M**2*m**2
target=0.4374643e-9   # GeV per entropy
def run(w, x0=None, xend=None):
    if x0 is None: x0=8*max(w,0.05)
    L=lambda x: u*u*(1-np.tanh((x-x0)/w))/2
    dL=lambda x: -u*u/(2*w)/np.cosh((x-x0)/w)**2
    def hof(Y,V,rho):
        a=1+Y; bq=V; c=-(rho+Y*Y/4)
        return (-bq+np.sqrt(bq*bq-4*a*c))/(2*a)
    def f(x,s):
        Y,V,b,N=s; Lx=L(x); h=hof(Y,V,Lx+b)
        return [V, 4*Lx-Y-3*h*V, -dL(x)-4*h*b, h]
    Y0=4*u*u; s0=[Y0,0.,0.,0.]   # start on the plateau (de Sitter, L=u^2 at x<<x0)
    if xend is None: xend=x0+6*w+400
    sol=solve_ivp(f,[0,xend],s0,method='DOP853',rtol=1e-11,atol=1e-16,dense_output=False)
    Y,V,b,N=sol.y[:,-1]; h=hof(Y,V,L(xend)+b)
    Z=Y*Y+V*V+3*h*Y*V-Y**3/2
    # comoving: cold energy ~ C Z/4 a^-3 ; entropy ~ a^-3; compute at end
    rho_c=C*Z/4; rho_r=C*b
    T=(30*rho_r/(g*np.pi**2))**0.25; s=4*rho_r/(3*T)
    return rho_c/s/target, Z*np.exp(3*N), T
if __name__=='__main__':
    print('u=%.6f  4u^2=%.5f'%(u,4*u*u))
    base=None
    for w in [0.01,0.1,0.5,1,2,3,4,6,8,10,12]:
        r,ZN,T=run(w)
        if base is None: base=ZN
        xx=np.pi*w/2; pred=(xx/np.sinh(xx))**2
        print('w=%5.2f  relic/target=%.4e  ZN/ZN(sudden)=%.3e  flat-space (pi w/2/sinh)^2=%.3e  T_end=%.3g GeV'%(w,r,ZN/base,pred,T))
        sys.stdout.flush()
