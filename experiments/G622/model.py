"""Finite-step erasure and cyclic work statistics from discrete thermal contacts."""
import itertools
from math import exp,log,cos,sin
import numpy as np

def entropy(p):
    return -sum(x*log(x) for x in (p,1-p) if x>0)

def predicted(c, alternative=False):
    mode=c['mode']
    if mode=='finitebath':
        p,q=c['input_p'],c['bath_p']
        d=(p-q)*sin(c['angle'])**2
        beta_gap=log((1-q)/q)
        # A swap transfers excitation d to the bath. The reversible equality omits both finite-bath penalties.
        return [entropy(p)-entropy(p-d) if alternative else beta_gap*d]
    p=c['input_p'] if not (mode=='side' and alternative) else .5
    angles=c['schedule']
    if mode=='path' and alternative:
        angles=np.linspace(0.,angles[-1],len(angles)+1)[1:]
    work=0.
    prev=0.
    for g in angles:
        work+=p*(g-prev)
        gprob=1/(1+exp(g))
        strength=1. if (mode=='kinetic' and alternative) else c['swap']
        p=(1-strength)*p+strength*gprob
        prev=g
    work-=prev*p
    if mode=='kinetic':
        return [p]
    if mode=='fluct':
        return [exp(-work) if alternative else 1.]
    return [float(work)]

def acquire(c,rng):
    if c['mode']=='finitebath':
        p,q=c['input_p'],c['bath_p']
        rho=np.diag(np.kron([1-p,p],[1-q,q])).astype(complex)
        v=np.eye(4,dtype=complex)
        angle=c['angle']
        v[1:3,1:3]=[[cos(angle),-1j*sin(angle)],[-1j*sin(angle),cos(angle)]]
        final=v@rho@v.conj().T
        a=np.trace(final.reshape((2,2,2,2)),axis1=1,axis2=3).real
        b=np.trace(final.reshape((2,2,2,2)),axis1=0,axis2=2).real
        def S(r): return -sum(x*log(x) for x in np.linalg.eigvalsh(r) if x>1e-15)
        f=float(b[1,1]); beta_gap=log((1-q)/q)
        heat=beta_gap*(f-q)
        mutual=S(a)+S(b)-S(final)
        diver=f*log(f/q)+(1-f)*log((1-f)/(1-q))
        delta=entropy(p)-S(a)
        records={'issued_weight':1.,'returned_weight':1.,'joint_populations':final.diagonal().real.tolist(),'post_contact_bath_excitation':f,
                 'entropy_loss_nats':delta,'mutual_information_nats':mutual,'bath_relative_entropy_nats':diver,'balance_residual':heat-delta-mutual-diver}
        assert abs(records['balance_residual'])<1e-12
        return [heat],records
    n=c['issues']
    if c['mode']=='side':
        # The unbiased bit and its imperfect correlated copy determine the controlled permutation.
        truth=rng.integers(0,2,size=n,dtype='int8').astype(bool)
        tag=np.logical_xor(truth,rng.random(n)<c['input_p'])
        bit=truth^tag
    else:
        bit=rng.random(n)<c['input_p']
    # Store sufficient statistics of every gap jump. The reset begins and ends with degenerate levels.
    counts=[]
    w=np.zeros(n)
    heat=np.zeros(n)
    prev=0.
    for gap in c['schedule']:
        w+=bit*(gap-prev)
        before=bit
        # A fresh thermal ancilla collides with probability s. It is discarded afterwards.
        bath=rng.random(n)<1/(1+exp(gap))
        bit=np.where(rng.random(n)<c['swap'],bath,bit)
        delta=before.astype(int)-bit.astype(int)
        heat+=gap*delta
        counts.append({'gap_in_kBT':gap,'transitions_00_01_10_11':np.bincount(2*before.astype(int)+bit.astype(int),minlength=4).tolist()})
        prev=gap
    w-=prev*bit
    assert np.max(abs(w-heat))<1e-11
    hist,cts=np.unique(np.round(w,10),return_counts=True)
    raw={'issued':n,'returned':n,'contacts':counts,'work_histogram_kBT':[[float(v),int(h)] for v,h in zip(hist,cts)],'terminal_ones':int(bit.sum()),'mean_heat_to_bath_kBT':float(heat.mean()),'mean_work_kBT':float(w.mean())}
    if c['mode']=='kinetic':out=bit.mean()
    elif c['mode']=='fluct':out=np.exp(-w).mean()
    else:out=heat.mean()
    return [float(out)],raw
