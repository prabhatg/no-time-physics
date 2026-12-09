"""Positive muon at rest. Time in units of the calibrated mean life, x=E/Emax."""
import cmath
import math
import numpy as np

def temporal(case, echo, moment=0):
    """Integral of exp(-t)exp(i phase) with an optional reversal at a pulse."""
    lo, hi, w, phi = [case[k] for k in ('lo','hi','w','phi')]
    turn=case['flip']
    edges=[lo]+([turn] if echo and lo<turn<hi else [])+[hi]
    ans=0j
    for a,b in zip(edges,edges[1:]):
        reverse=echo and a>=turn
        s=complex(-1,-w if reverse else w)
        off=phi+(2*w*turn if reverse else 0)
        def primitive(t):
            return cmath.exp(s*t)*(1/s if moment==0 else t/s-1/s**2)
        ans+=cmath.exp(1j*off)*(primitive(b)-primitive(a))
    return ans.real

def energy(a,b):
    def integ(n):return (b**(n+1)-a**(n+1))/(n+1)
    return (2*(3*integ(2)-2*integ(3)), 2*(2*integ(3)-integ(2)),2*(2*integ(4)-integ(3)))

def forecast(study,c,rival=False):
    A,D,M=energy(c['x0'],c['x1'])
    S=math.exp(-c['lo'])-math.exp(-c['hi'])
    H=(c['lo']+1)*math.exp(-c['lo'])-(c['hi']+1)*math.exp(-c['hi'])
    C=temporal(c,study=='T546' and not rival)
    P=c['P']
    if study in ('T545','T546'):
        if rival and study=='T545':C=S*math.cos(c['phi']+c['w']*(H/S))
        return P*D*C/2
    if study=='T547':
        if rival:return H/S
        return (A*H+P*D*temporal(c,False,1)/2)/(A*S+P*D*C/2)
    if study=='G608':
        if rival:return 0
        # covariance conditional on the temporal window; sign is ±1, X is energy-band tag.
        return P*C/(2*S)*(D-A*energy(0,1)[1])
    if study=='G609':
        if rival:return 0
        return P*M*C/3

def observe(study,c,seed):
    rng=np.random.Generator(np.random.PCG64(seed))
    n=c['N']
    # Rejection sampler for x from normalized inclusive spectrum.
    x=np.empty(n); k=0
    while k<n:
        y=rng.random(n-k); accept=rng.random(n-k)<y*y*(3-2*y)
        m=int(accept.sum());x[k:k+m]=y[accept];k+=m
    t=rng.exponential(1,n)
    ph=c['phi']+c['w']*t
    if study=='T546':ph=np.where(t<c['flip'],ph,c['phi']+c['w']*(2*c['flip']-t))
    a=c['P']*(2*x-1)/(3-2*x)*np.cos(ph)
    r=rng.random(n)
    u=(4*r-2+a)/(1+np.sqrt((1-a)**2+4*a*r))
    gate=(t>=c['lo'])&(t<c['hi']); band=(x>=c['x0'])&(x<c['x1']); selected=gate&band
    signs=np.where(u>=0,1.,-1.)
    if study in ('T545','T546'):v=signs*selected
    elif study=='T547':v=t[selected&(u>=0)]
    elif study=='G608':
        xx=band[gate].astype(float);ss=signs[gate]
        v=(xx-xx.mean())*(ss-ss.mean())
    else:v=x*u*selected
    h=np.histogramdd((t,x,u),bins=([0,c['lo'],c['hi'],np.inf],[0,c['x0'],c['x1'],1],[-1,0,1]))[0]
    return float(np.mean(v)), {'issued':n,'outside_time':int((~gate).sum()),'time_gate':int(gate.sum()),'outside_energy_inside_time':int((gate&~band).sum()),'band_time':int(selected.sum()),'denominator':int(len(v)),'sum':float(v.sum()),'sumsq':float(v@v),'mc_se':float(v.std()/math.sqrt(len(v))),'hist_t_x_direction':h.astype(int).tolist()}
