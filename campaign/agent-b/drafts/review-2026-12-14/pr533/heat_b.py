# Agent B check of A's LAW-0247 headline: does reheating after a smooth exit run into the electroweak crossover?
# Same model as B's smooth_b.py (vacuum v -> dust d -> radiation b), now reading the plasma temperature from b.
import numpy as np
from scipy.integrate import solve_ivp
M=2.435e18; m=5.43157e-12; g=106.75; C=3*M*M*m*m
Tof=lambda b: (30*b*C/(np.pi**2*g))**0.25
def hub(r,y,v): return (np.sqrt(v*v+(1+y)*(4*r+y*y))-v)/(2*(1+y))
def run(hinf,gr,wid=2.0):
    v0=hinf**2; z0=[4*v0,0.0,v0,0.0,1e-30]; xc=8.0/hinf; g_=gr*hinf
    c=lambda x:hinf*0.5*(1+np.tanh((x-xc)/(wid/hinf)))
    def f(x,z):
        Y,V,vv,d,b=z; h=hub(vv+d+b,Y,V)
        return [V,4*vv+d-Y-3*h*V,-c(x)*vv,-3*h*d+c(x)*vv-g_*d,-4*h*b+g_*d]
    xs=np.linspace(0,60/hinf+400,200001)
    s=solve_ivp(f,(xs[0],xs[-1]),z0,t_eval=xs,rtol=1e-10,atol=1e-20,method='DOP853',max_step=0.2)
    T=Tof(np.maximum(s.y[4],1e-40)); i=np.argmax(T)
    j=np.where((np.arange(len(T))>i)&(T<170))[0][0]
    return T[i],(s.y[2][j]+s.y[3][j])/s.y[4][j]
print("H_inf/m  Gamma/H_inf   T_max (GeV)   (vacuum+dust)/plasma at T=170 GeV")
for hinf,gr in ((0.1,0.3),(0.1,1.0),(0.1,4.0),(0.15,0.3),(0.15,4.0)):
    a,b=run(hinf,gr); print("  %.2f      %.1f        %6.1f         %.3f"%(hinf,gr,a,b))
