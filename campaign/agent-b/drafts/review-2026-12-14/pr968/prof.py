import numpy as np
from scipy.integrate import solve_ivp
bv=0.5
def run(eps):
    w=np.sqrt(1+bv*eps)
    def rhs(r,y): f,fp=y; return [fp, bv*f*((1-f*f)*(1-3*f*f)-eps)-2*fp/r]
    def miss(f0):
        e1=lambda r,y: y[0]; e1.terminal=True
        e2=lambda r,y: y[1]; e2.terminal=True; e2.direction=1
        s=solve_ivp(rhs,[1e-6,120],[f0,0],rtol=1e-12,atol=1e-14,events=[e1,e2],max_step=0.05)
        return (-1 if s.t_events[0].size else 1), s
    lo,hi=None,None
    fs=np.sqrt((4+np.sqrt(16-12*(1-eps)))/6)
    grid=fs-np.logspace(-1,-15,300)
    ms=[miss(x)[0] for x in grid]
    k=[i for i in range(len(ms)-1) if ms[i]!=ms[i+1]][0]
    lo,hi=grid[k],grid[k+1]; mlo=ms[k]
    for _ in range(80):
        m=(lo+hi)/2
        if miss(m)[0]==mlo: lo=m
        else: hi=m
    _,s=miss(lo)
    r,f,fp=s.t,s.y[0],s.y[1]
    i=np.argmin(np.abs(f)); r,f,fp=r[:i+1],f[:i+1],fp[:i+1]
    Q=4*np.pi*np.trapezoid(w*f**2*r**2,r)
    Vt=f**2/2*(1+bv*(1-f**2)**2)
    E=4*np.pi*np.trapezoid((0.5*fp**2+0.5*w**2*f**2+Vt)*r**2,r)
    half=r[np.argmin(np.abs(f**2-f[0]**2/2))]
    return lo,Q,E/Q,half,r[-1]
for eps in [0.15,0.30,0.50]:
    print("eps=%.2f f0=%.6f Q=%.2f E/Q=%.5f r_half=%.3f rmax=%.1f"%((eps,)+run(eps)))
print("A: 0.15 -> 4325.24, 1.05729, 9.616; 0.30 -> 651.62, 1.11333, 4.763; 0.50 -> 179.39, 1.17907, 2.764")
