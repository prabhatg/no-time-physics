"""Three equal-gap cells. Compare a path-amplitude forecast with a density-matrix apparatus."""
from collections import defaultdict
from math import cos,sin
import numpy as np

def flip(x, site):
    a,b=(x>>2)&1,(x>>(2-site))&1
    return x^((a^b)<<2)^((a^b)<<(2-site))

def initial(c, decorrelate=False):
    p=dict((int(k,2),w) for k,w in c['preparation'].items())
    if not decorrelate:
        return p
    marg=[sum(w*((s>>q)&1) for s,w in p.items()) for q in (2,1,0)]
    return {k:np.prod([u if (k>>q)&1 else 1-u for q,u in zip((2,1,0),marg)]) for k in range(8)}

def observable(c,dist,start):
    mode=c['mode']
    bit=lambda k,s: (k>>(2-s))&1
    if mode=='echo':
        return [dist[start]]
    if mode=='correlations':
        return [sum(dist[k]*bit(k,0)*bit(k,2) for k in range(8))]
    out=[sum(dist[k]*bit(k,0) for k in range(8))]
    if mode=='order':
        out.append(sum(dist[k]*bit(k,1) for k in range(8)))
    return out

def predicted(c, alternative=False):
    mode=c['mode']
    schedule=list(c['schedule'])
    if alternative and mode=='order':
        schedule=sorted(schedule,key=lambda z:z[0])
    result=None
    for start,weight in initial(c,alternative and mode=='correlations').items():
        amp={(start,()):1.+0j}
        for idx,(cell,angle,read) in enumerate(schedule):
            new=defaultdict(complex)
            for (s,tag),z in amp.items():
                for exchanged,t,coef in [(False,s,cos(angle)),(True,flip(s,cell),-1j*sin(angle))]:
                    record=tag
                    if alternative and mode=='coherent':
                        record+=((idx,exchanged),)
                    skip_read = (mode=='dephase' and not alternative) or (mode=='echo' and alternative)
                    if read and not skip_read:
                        record+=((idx,(t>>(2-cell))&1),)
                    new[t,record]+=z*coef
            amp=new
        prob=[0.]*8
        for (s,record),z in amp.items():
            prob[s]+=abs(z)**2
        obs=np.asarray(observable(c,prob,start))
        result=weight*obs if result is None else result+weight*obs
    return [float(x) for x in result]

def acquire(c,rng):
    # Build swap matrices directly as transpositions of tensor indices.
    dim=8
    identities=np.eye(dim,dtype=complex)
    swaps={s:identities.reshape((2,2,2,dim)).swapaxes(0,s).reshape((dim,dim)) for s in (1,2)}
    raw={'issued_weight':1.,'returned_weight':1.,'conditional_final_distributions':{}}
    result=None
    for start,weight in initial(c).items():
        rho=np.outer(identities[start],identities[start])
        for cell,angle,read in c['schedule']:
            eig,V=np.linalg.eigh(swaps[cell])
            U=(V*np.exp(-1j*angle*eig))@V.conj().T
            rho=U@rho@U.conj().T
            if read:
                bits=(np.arange(dim)>>(2-cell))&1
                rho*=bits[:,None]==bits[None,:]
        p=rho.diagonal().real
        assert abs(p.sum()-1)<1e-12 and p.min()>-1e-12
        raw['conditional_final_distributions'][format(start,'03b')]=[round(float(x),13) for x in p]
        obs=np.asarray(observable(c,p,start))
        result=weight*obs if result is None else result+weight*obs
    return [float(x) for x in result],raw
