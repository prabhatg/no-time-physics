"""Synthetic draws. Every trial including inconsistent bands counts."""
import numpy as np
from flint import ctx,arb
ctx.prec=192
rng=np.random.default_rng(37606)
r=16/65
trials=4096
for n,g in [(1000,.15),(250000,.012)]:
    u=rng.chisquare(n,trials)
    w=rng.normal(size=trials)
    v=rng.chisquare(n-1,trials)
    a=r*np.sqrt(u)+np.sqrt(1-r*r)*w
    h=a/np.sqrt(a*a+(1-r*r)*v)
    lo=np.maximum(-r,h-g)
    hi=np.minimum(r,h+g)
    ok=hi>=lo
    eps=1-np.maximum(0,np.maximum(lo,-hi))/r
    print('N guard invalid',n,g,(~ok).sum())
    for s,D in [(1,640),(4,5005)]:
        c,m=189/D,64*s/D/np.sqrt((1+s)*(9+s))
        width=m*np.sqrt(np.maximum(0,2*eps))
        L,U=c*lo-width,c*hi+width
        y=r*c
        alt=16*189/65/(((5+s)*(5+2*s)-8)**2-4*(5+s)**2)
        hits=(ok&(L<=y)&(y<=U)).sum()
        narrow=(ok&((U-L)<.03)).sum()
        reject=(ok&((alt<L)|(alt>U))).sum()
        print('shift hits narrow reject_double median_half',s,hits,narrow,reject,'%.9g'%np.median((U-L)[ok]/2))
        if n>1000:
            assert hits>=.99*trials
            if s==1:assert narrow>.90*trials
        # exact population center and guard only, interval arithmetic
        R=arb(16)/65
        W=arb(64*s)/D/arb((1+s)*(9+s)).sqrt()*(2*arb(str(g))/R).sqrt()
        l=arb(189)/D*(R-arb(str(g)))-W
        j=arb(189)/D*R+W
        print('centered guard interval',l.str(12),j.str(12))
