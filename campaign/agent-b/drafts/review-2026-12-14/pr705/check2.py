"""Agent B LAW-0332 check 2: even/odd parity split against inner size R/host.
Hypothesis: the SJ state of the massless 1+1 diamond differs from the Minkowski
vacuum in its even sector (SJ even modes carry a constant shift, Johnston 2009;
Afshordi-Aslanbeigi-Sorkin 2012), so the even-probe rate error should shrink as
the inner diamond shrinks relative to the host, while odd probes stay geometric."""
import numpy as np
from amod import modes,restrict
pi=np.pi
rng=np.random.default_rng(3321)
res={}
n=3000
for j in range(4):
    u=np.sort(rng.uniform(-1,1,n));v=rng.uniform(-1,1,n)
    B=np.tril(v[:,None]>v,-1).astype(float)*.5;D=B.T-B
    k=int(np.sqrt(n)*5.5)//2*2
    s,U=modes(D,n,k)
    for R in (.25,.5):
        mask=np.maximum(abs(u),abs(v))<R
        ent,P,G,b,_=restrict(D,s,U,mask,1)
        uu,vv=u[mask],v[mask];t=(uu+vv)/2;x=(uu-vv)/2
        mid=(abs(t)+abs(x))<.8*R
        z=lambda fu,fv:pi/R*((R*R-uu*uu)*fu+(R*R-vv*vv)*fv)
        for name,phi,tg in (('t even',(uu+vv)/2,z(.5,.5)),
                            ('tx odd',(uu*uu-vv*vv)/4,z(uu/2,-vv/2)),
                            ('t^2+x^2 even',(uu*uu+vv*vv)/2,z(uu,vv))):
            obs=P@(G@(P.T@phi))
            a=(obs[mid]@tg[mid])/(tg[mid]@tg[mid])
            res.setdefault((R,name),[]).append(a)
    print('host',j,flush=True)
print("n=3000, 4 hosts, host half-height 1: best multiplicative rate vs conformal flow (1 = geometric)")
for (R,name),v in sorted(res.items()):
    v=np.array(v);print(f"R={R:.2f} {name:14s} scale {v.mean():.3f} ± {v.std(ddof=1)/2:.3f}")
