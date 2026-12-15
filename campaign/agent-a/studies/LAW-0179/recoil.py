"""Joint vacuum transition. Sum over all signs independently, including modes of zero momentum."""
from modal import batches
import numpy as np
for L in (8,16,32,64):
    data=list(batches(L))
    for kind in ('null','kick','echo'):
        cumulant=np.zeros(2)
        phi=np.zeros(3)
        phi2=np.zeros(3)
        pair=np.zeros((3,3))
        first=np.zeros(3)
        for k,w,g in data:
            mu=np.divide(g,2*w,out=np.zeros_like(g),where=w>0)
            if kind=='null':mu*=0
            if kind=='echo':mu*=2*(1-np.cos(w))
            c=np.cos(k)
            wt=mu.sum(axis=1)
            phi+=wt@(c-1)
            phi2+=wt@(np.cos(2*k)-1)
            pair+=c.T@(wt[:,None]*c)-wt.sum()
            first+=(mu*w).sum(axis=1)@c
            cumulant+=[(mu*w).sum(),(mu*w*w).sum()]
        u=np.exp(phi)
        cov=np.exp(pair)
        np.fill_diagonal(cov,(1+np.exp(phi2))/2)
        cov-=np.outer(u,u)
        field,var=cumulant
        recoil=2*(3-u.sum())
        cross=-2*u@(first-field)
        mean=field+recoil
        variance=var+4*cov.sum()+2*cross
        assert variance>=0
        g=.25
        def quartic(b):
            second=var+field**2+(4*cov.sum()+recoil**2)+2*(cross+field*recoil)
            return -g**2*(4*g**2+second-2*b*mean+b*b)/12
        estimate=3*(quartic(1)-quartic(-1))/g**2
        print(L,kind,'field %.9f recoil %.9f total %.9f variance %.9f cov %.9f Q+ %.9f Q- %.9f inferred %.9f'%(field,recoil,mean,variance,cross,quartic(1),quartic(-1),estimate))
        assert abs(mean-estimate)<1.e-10
        if kind=='null':assert mean==0 and variance==0
        else:assert 0<recoil<12
        if L==32:
            if kind=='null':test={}
            test[kind]=mean
        if L==64:assert abs(test[kind]-mean)<.001
