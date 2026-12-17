# Order-of-magnitude check of A's rest-start overproduction (565x at 5.43 meV) with B's own linear model:
# Y''+(3/(2x))Y'+Y = eps(T) h^2, h=1/(2x), eps=1-3w from A's Saikawa-Shirai table, T from H(T)=1.66 sqrt(g) T^2/Mpl.
import numpy as np, csv
from scipy.integrate import solve_ivp
rows=[r for r in csv.DictReader(open('/home/claude/scratch/w531/campaign/agent-a/studies/LAW-0246/sm.csv'))]
T=np.array([float(r['GeV']) for r in rows]); w=np.array([float(r['w']) for r in rows]); g=np.array([float(r['grho']) for r in rows])
o=np.argsort(T); T,w,g=T[o],w[o],g[o]
eps=lambda t: np.interp(np.log(t),np.log(T),1-3*w)
gr=lambda t: np.interp(np.log(t),np.log(T),g)
Mpl=2.435e18*np.sqrt(8*np.pi)
for m in (5.43157e-12,20e-12):
    Hof=lambda t:1.66*np.sqrt(gr(t))*t*t/Mpl
    def Tof(h):  # invert H=h m
        lo,hi=1.0,1e6
        for _ in range(80):
            mid=np.sqrt(lo*hi)
            if Hof(mid)>h*m: hi=mid
            else: lo=mid
        return mid
    h0=Hof(1e4)/m; x0=1/(2*h0); x1=1/(2*Hof(100.0)/m)
    xs=np.geomspace(x0,x1,4000); Ts=np.array([Tof(1/(2*x)) for x in xs])
    E=lambda x: np.interp(np.log(x),np.log(xs),eps(Ts))
    f=lambda x,z:[z[1],E(x)/(4*x*x)-z[0]-1.5*z[1]/x]
    s=solve_ivp(f,(x0,x1),[0,0],rtol=1e-9,atol=1e-14,method='DOP853',max_step=0.05)
    Y,V=s.y[:,-1]; q=Y-E(x1)/(4*x1*x1); A=np.hypot(q,V)*x1**0.75
    print("m=%.2f meV: start h=%.3g, comoving free amplitude %.2e, ratio to 1.2e-6: %.0f"%(m*1e12,h0,A,A/1.2e-6))
