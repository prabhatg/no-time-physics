import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(7)
def cr(th):
    s=lambda a,b:np.sin((a-b)/2)
    a,b,c,d=th
    return s(a,c)*s(b,d)/(s(a,d)*s(b,c))
def flow(th0,harm):
    # random time-dependent coefficients
    k=rng.normal(size=6)
    def f(t,y):
        a=1+0.5*np.sin(k[0]*t);b=0.7*np.cos(k[1]*t+k[2]);c=0.4*np.sin(k[3]*t)
        r=a+b*np.cos(y)+c*np.sin(y)
        if harm: r=r+0.15*np.cos(2*y)
        return r
    return solve_ivp(f,[0,5],th0,rtol=1e-12,atol=1e-12).y[:,-1]
th0=np.array([.17,1.23,3.05,4.83])
print("1. Any phase flow d(theta)/dt = a(t)+b(t)cos(theta)+c(t)sin(theta) is a Riccati equation for tan(theta/2),")
print("   so it acts by Mobius maps and keeps the sine cross ratio of four phases.")
for trial in range(3):
    print(f"   first-harmonic flow {trial}: emitted {cr(th0):.10f}  received {cr(flow(th0,False)):.10f}")
print(f"   with an added cos(2 theta) term: received {cr(flow(th0,True)):.10f}")
print("   So the four-pulse relation tests that the phase equation has only first harmonics, whatever the gravity theory.")
print()
print("2. Mean-geometry loss: TOV is nonlinear in p_r, so E[f(p)] != f(E[p]); the missing term is a variance (Jensen).")
print("   This is the standard limit of semiclassical gravity (stress fluctuations: stochastic gravity, Hu-Verdaguer).")
