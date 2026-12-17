# Agent B: does the inflaton's mass after inflation decide whether a dynamical exit prepares the scalaron?
# Units as A: x=mt, h=H/m, densities over C=3M^2m^2. Inflaton s=phi/(sqrt3 M): energy s'^2/2+v, trace 4v-s'^2.
# Small-field quartic hilltop v=v0(1-(s/mu)^4)^2, flat at the top (no eta problem), field mass at the minimum
# m_phi/m = sqrt(32 v0)/mu. Local friction gamma (Gamma/m) feeds a traceless bath b. Nothing is scheduled in time.
import numpy as np, sys
from scipy.integrate import solve_ivp
hinf=0.1; v0=hinf**2
def run(mu,gam,N0=8.0,xend=700.0):
    s0=mu*mu*np.sqrt(3.0/(16*N0))
    vf=lambda s: v0*(1-(s/mu)**4)**2
    dv=lambda s: 2*v0*(1-(s/mu)**4)*(-4*s**3/mu**4)
    sp0=-dv(s0)/(3*hinf)
    def hub(r,y,V): return (np.sqrt(V*V+(1+y)*(4*r+y*y))-V)/(2*(1+y))
    def f(x,z):
        Y,V,s,p,b=z; r=p*p/2+vf(s)+b; h=hub(r,Y,V)
        return [V,4*vf(s)-p*p-Y-3*h*V,p,-(3*h+gam)*p-dv(s),gam*p*p-4*h*b]
    mphi=np.sqrt(32*v0)/mu
    s=solve_ivp(f,(0,xend),[4*vf(s0),0,s0,sp0,0],rtol=1e-10,atol=1e-22,method='DOP853',max_step=min(0.2,0.3/mphi))
    Y,V,ss,p,b=s.y[:,-1]; r=p*p/2+vf(ss)+b; h=hub(r,Y,V)
    q=Y-(4*vf(ss)-p*p); amp=np.sqrt(q*q+V*V/(1+Y))
    return mphi, amp*(1/(2*h))**0.75, (p*p/2+vf(ss))/b
if __name__=="__main__":
 print("H_inf=0.1 m. Comoving free scalaron amplitude after a dynamical hilltop exit (all of the dark matter ~1.2e-6)")
 print("  mu      m_phi/m   Gamma/m   free amplitude   inflaton/bath at end")
 for mu in (1.2,0.6,0.2,0.05):
     for gam in (0.05,0.2):
         mp,a,res=run(mu,gam); print(" %.2f    %6.2f    %.2f      %.2e        %.1e"%(mu,mp,gam,a,res),flush=True)
