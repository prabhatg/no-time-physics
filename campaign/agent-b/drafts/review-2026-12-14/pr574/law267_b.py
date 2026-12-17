# Agent B independent Floquet check for LAW-0267 (flat space; H/m ~ 6e-11)
import numpy as np
from scipy.integrate import solve_ivp
G=1555848.307; M=2.435e18; f=(.938272*M)**.5; m=32**.5*G**2/f
print("m = %.2f GeV (A: 9059.32); G/m = %.2f; G^4/m^4 = %.3e"%(m,G/m,(G/m)**4))
# tau = m t, x = |Phi|/f: eps = 16 x'^2 + (1-x^4)^2 ; x'' = x^3 (1-x^4)/4
def Vpp(x): return (-24*x**2*(1-x**4)+32*x**6)/32.0
def rhs(t,y,k2):
    x,v,a,b,c,d=y
    w=k2+Vpp(x)
    return [v, x**3*(1-x**4)/4, b, -w*a, d, -w*c]
for eps in (0.5,):
    x0=(1-eps**.5)**.25  # inner turning point
    # period: integrate until v crosses zero upward twice
    ev=lambda t,y,k2: y[1]; ev.direction=1
    s=solve_ivp(rhs,[0,200],[x0,0,1,0,0,1],args=(0.0,),events=ev,rtol=1e-11,atol=1e-13)
    T=[t for t in s.t_events[0] if t>1e-3][0]
    print("energy fraction %.2f: inner turning point x0=%.4f, period T*m = %.4f"%(eps,x0,T))
    best=(0,0)
    rows=[]
    for kap in np.linspace(0.02,1.0,197):
        s=solve_ivp(rhs,[0,T],[x0,0,1,0,0,1],args=(kap**2,),rtol=1e-11,atol=1e-13)
        a,b,c,d=s.y[2:,-1]; tr=a+d
        mu=max(abs(np.roots([1,-tr,1])))
        rows.append((kap,mu))
        if mu>best[1]: best=(kap,mu)
    band=[k for k,mu in rows if mu>=2.3]
    print("max Floquet multiplier per period %.3f at k/m = %.3f"%(best[1],best[0]))
    print("band with multiplier >= 2.3: k/m in [%.3f, %.3f]"%(min(band),max(band)) if band else "no band >= 2.3")
    # crude period count: energy budget G^4 vs vacuum band energy ~ k^2 dk omega/(4pi^2) * growth^2N
    kb=np.array(band) if band else np.array([best[0]]); dk=(kb.max()-kb.min()+0.005)
    rho_vac=(kb.mean()**2*dk*np.sqrt(kb.mean()**2+1)/(4*np.pi**2))  # in m^4 units
    N=np.log((G/m)**4/rho_vac)/(2*np.log(2.3))
    print("crude vacuum-start estimate with growth 2.3: N ~ %.1f periods (A's certified bound: 24); doubled for squeezing ~ %.1f (A: 48)"%(N,2*N))
