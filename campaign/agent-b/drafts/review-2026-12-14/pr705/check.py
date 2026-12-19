"""Agent B LAW-0332 check: is the phi=t failure a zero-mode (infrared) effect?
Uses A's own restriction code (amod.py = modular.py) and adds probes that do not
overlap the {1, t} zero-mode pair: the even cubic t^3+3tx^2 and the derivative-type
quadratic t^2+x^2 ... compared with the conformal Killing flow
zeta=(pi/R)[(R^2-u^2)d_u+(R^2-v^2)d_v]."""
import numpy as np
from amod import modes,restrict
pi=np.pi;R=.5
def zeta(fu,fv,u,v): return pi/R*((R*R-u*u)*fu+(R*R-v*v)*fv)
probes={ # name: (phi(u,v), dphi/du, dphi/dv)
 't (even, zero-mode partner)':(lambda u,v:(u+v)/2,lambda u,v:.5+0*u,lambda u,v:.5+0*v),
 'tx (odd)':(lambda u,v:(u*u-v*v)/4,lambda u,v:u/2,lambda u,v:-v/2),
 't^3+3tx^2 (even, no zero mode)':(lambda u,v:(u**3+v**3)/2,lambda u,v:1.5*u*u,lambda u,v:1.5*v*v),
 'x^3+3t^2x (odd cubic)':(lambda u,v:(u**3-v**3)/2,lambda u,v:1.5*u*u,lambda u,v:-1.5*v*v),
 't - local mean removed':None}
rng=np.random.default_rng(3320)
out={k:[] for k in probes}
for n in (2000,):
  for j in range(6):
    u=np.sort(rng.uniform(-1,1,n));v=rng.uniform(-1,1,n)
    B=np.tril(v[:,None]>v,-1).astype(float)*.5;D=B.T-B
    k=int(np.sqrt(n)*5.5)//2*2
    s,U=modes(D,n,k)
    mask=np.maximum(abs(u),abs(v))<R
    ent,P,G,b,res=restrict(D,s,U,mask,1)
    uu,vv=u[mask],v[mask];t=(uu+vv)/2;x=(uu-vv)/2
    mid=(abs(t)+abs(x))<.8*R
    for name,p in probes.items():
        if p is None: continue
        f,fu,fv=p
        phi=f(uu,vv);obs=P@(G@(P.T@phi));tg=zeta(fu(uu,vv),fv(uu,vv),uu,vv)
        a=(obs[mid]@tg[mid])/(tg[mid]@tg[mid])
        rms=np.linalg.norm((obs-tg)[mid])/np.linalg.norm(tg[mid])
        # how much of phi survives projection onto retained modes
        keep=np.linalg.norm(P@(P.T@phi))/np.linalg.norm(phi)
        out[name].append((a,rms,keep))
    print('host',j,'done',flush=True)
print("n=2000, 6 hosts, R=.5, cutoff z=1 (A's nominal). scale = best multiplicative rate vs conformal flow; rms before fitting; kept = fraction of the probe in retained modes")
for name,v in out.items():
    if not v: continue
    v=np.array(v);m=v.mean(0);se=v.std(0,ddof=1)/np.sqrt(len(v))
    print(f"{name:34s} scale {m[0]:.3f}±{se[0]:.3f}  rms {m[1]:.3f}±{se[1]:.3f}  kept {m[2]:.3f}")
