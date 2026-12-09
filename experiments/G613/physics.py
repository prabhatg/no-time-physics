"""Fixed electron energy slices of an allowed unpolarized neutron beta spectrum.
Dimensionless electron total energy E, endpoint Q, mass m. A spherical recoil
detector is idealized. Time unit is L M/p_unit. See the study protocol.
"""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss

def kine(c):
    E,m,Q=c['E'],c['m'],c['Q']
    return math.sqrt(E*E-m*m),Q-E

def angular(c, b):
    p,_=kine(c)
    return c['a']*p/(c['E']+b*c['m'])

def meter(c,u,study,rival=False):
    p,k=kine(c);p2=p*p+k*k+2*p*k*u
    if study=='T548':
        if rival:p2=np.full_like(u,p*p+k*k+2*p*k*angular(c,c['b'])/3)
        return (c['L']/np.sqrt(p2)<c['gate']).astype(float),np.ones_like(u)
    if study=='T549':
        t=c['L']/np.sqrt(p2)
        return np.cos(c['w']*t),np.ones_like(u)
    if study=='G612':
        # mean squared impulse above a mechanical comparator threshold
        tag=p2>=c['cut']
        return np.where(tag,p2,0),tag.astype(float)
    if study=='T550':
        # Impulse followed by uniform force over a calibrated radial drift.
        # Work per unit mass is V per flight, so (v_final)^2=v0^2+2V.
        total=p2+2*c['V']
        ret=total>0
        t=2*c['L']/(np.sqrt(p2)+np.sqrt(np.maximum(total,0)))
        if rival:t=c['L']/np.sqrt(p2);ret=np.ones(len(u),bool)
        return np.where(ret,np.sin(c['w']*t),0),np.ones_like(u)
    if study=='T551':
        t=c['L']/np.sqrt(p2)
        # window with recovery probability 1-exp(-t/dead), including missed records.
        rec=np.ones_like(t) if c['dead']==0 else -np.expm1(-t/c['dead'])
        if rival:rec=np.full_like(t,c['flat_eff'])
        return np.where(t<c['gate'],rec,0),np.ones_like(t)
    if study=='G613':
        # recoil calibration has differential quadratic response after a one-point gain anchor
        y=p2+c['curve']*p2*(p2-c['anchor'])
        if rival:y=p2
        return y,np.ones_like(u)
    raise ValueError(study)

def edges(study,c,rival):
    p,k=kine(c); vals=[-1.,1.]
    if study in ('T548','T551'):vals.append(((c['L']/c['gate'])**2-p*p-k*k)/(2*p*k))
    if study=='G612':vals.append((c['cut']-p*p-k*k)/(2*p*k))
    if study=='T550' and not rival:vals.append((-2*c['V']-p*p-k*k)/(2*p*k))
    return sorted(set(max(-1.,min(1.,v)) for v in vals))

def forecast(study,c,rival=False,degree=96):
    if study=='T552':
        # p(true recorded)=e^-r d. A true decay is recorded with probability eff;
        # a background wins if its first time is below the true return or the gate.
        e=c['eff'];t=c['delay'];g=c['gate'];r=c['r']
        if rival:return (1-e)*(1-math.exp(-r*g))
        return e*(1-math.exp(-r*t))+(1-e)*(1-math.exp(-r*g))
    if study=='G614':
        # Probability up to an independently calibrated odd angular acceptance 1+s u
        k=angular(c,c['b']) if not rival else angular(c,0)*c['Eref']/(c['Eref']+c['b']*c['m']);s=c['odd']
        return (k+s)/(3+k*s)
    beta=angular(c,c['b'])
    if study=='G612' and rival: beta=0
    xx,weights=leggauss(degree); total=0.; norm=0.; tmean=0.
    ed=edges(study,c,rival)
    for lo,hi in zip(ed,ed[1:]):
        u=lo+(xx+1)*(hi-lo)/2;w=weights*(hi-lo)/2*(1+beta*u)/2
        z,v=meter(c,u,study,rival)
        total+=w@z;norm+=w@v
        if study=='T549':
            p,k=kine(c);tmean+=w@(c['L']/np.sqrt(p*p+k*k+2*p*k*u))
    if study=='T549' and rival:return math.cos(c['w']*tmean)
    return float(total/norm)

def measure(study,c,seed):
    rng=np.random.Generator(np.random.PCG64(seed));n=c['N']
    if study=='T552':
        true=rng.random(n)<c['eff']; accidental=(rng.exponential(1/c['r'],n) if c['r'] else np.full(n,np.inf))
        win=accidental<np.where(true,c['delay'],c['gate'])
        missed=(~true)&(~win)
        vals=win.astype(float)
        hist={'true_first':int((true&~win).sum()),'accidental_first':int(win.sum()),'no_record':int(missed.sum())}
    else:
        k=angular(c,c['b']);r=rng.random(n)
        u=(4*r-2+k)/(1+np.sqrt((1-k)**2+4*k*r))
        p,q=kine(c);mag=np.hypot(p+q*u,q*np.sqrt(1-u*u))
        t=c['L']/mag
        valid=np.ones(n,bool)
        if study=='T548':vals=(t<c['gate']).astype(float)
        elif study=='T549':vals=np.cos(c['w']*t)
        elif study=='G612':valid=mag**2>=c['cut'];vals=mag[valid]**2
        elif study=='T550':
            # Resolve time as first positive root of half F t²+v t-L=0.
            field=c['V']/c['L']
            v2=mag**2+2*field*c['L']; reached=v2>0
            if field: tt=(np.sqrt(np.maximum(0,v2))-mag)/field
            else: tt=t
            vals=np.where(reached,np.sin(c['w']*tt),0)
        elif study=='T551':
            recovery=rng.exponential(c['dead'],n)
            vals=((t<c['gate'])&(t>recovery)).astype(float)
        elif study=='G613':
            v=mag*mag;vals=v*(1+c['curve']*(v-c['anchor']))
        elif study=='G614':
            valid=rng.random(n)<(1+c['odd']*u)/(1+abs(c['odd']))
            vals=u[valid]
        hist={'angular_hist_16':np.histogram(u,16,(-1,1))[0].tolist(),
              'flight_hist_edges':[0,0.5,1,1.5,2,3,5,'inf'],
              'flight_hist':np.histogram(t,[0,.5,1,1.5,2,3,5,np.inf])[0].tolist(),
              'returned_for_mean':int(valid.sum())}
        if study=='T550':hist['turns_before_detector']=int((~reached).sum())
        if study=='T548' or study=='T551':hist['record_misses']=int(n-vals.sum())
    hist.update(issued=n,denominator=len(vals),sum=float(vals.sum()),sumsq=float(vals@vals),mc_se=float(vals.std()/math.sqrt(len(vals))))
    return float(np.mean(vals)),hist
