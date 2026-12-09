"""Finite emission cascade. Forecasts sum the competing next contacts; acquisition draws individual lifetimes."""
from functools import lru_cache
from itertools import product
from math import prod
import numpy as np

def transfer(rates, k, s, replace=False):
    """Laplace transform and its first derivative for the kth release."""
    @lru_cache(None)
    def visit(left, n):
        if not n:
            return 1., 0.
        total = sum(rates[i] for i in left)
        z, dz = 0., 0.
        for i in left:
            next_left = left if replace else tuple(j for j in left if i != j)
            a, b = visit(next_left, n-1)
            factor = rates[i] / (total+s)
            z += factor*a
            dz += factor*(b-a/(total+s))
        return z, dz
    return visit(tuple(range(len(rates))), k)

def predicted(c, alternative=False):
    mode,rates,k=c['mode'],c['rates'],c['k']
    n=len(rates)
    omega, mu = c['frequency'], c['relaxation']
    if mode=='yield':
        q=c['ready']
        p=[-np.expm1(-r*c['deadline']) for r in rates]
        if alternative:
            p=[x*q for x in p]
        answer=sum(prod(v if x else 1-v for v,x in zip(p,mask)) for mask in product((0,1),repeat=n) if sum(mask)>=k)
        return [float(answer*(1 if alternative else q))]
    if mode=='heat':
        E=c['energies']
        def calorimeter(left, count):
            if not count:
                return 0
            total=sum(rates[i] for i in left)
            return sum(rates[i]/total*(E[i]+calorimeter(tuple(j for j in left if j!=i),count-1)) for i in left)
        return [k*sum(a*b for a,b in zip(rates,E))/sum(rates) if alternative else calorimeter(tuple(range(n)),k)]
    if mode=='disorder' and alternative:
        rates=[sum(rates)/n]*n
    def L(s):
        return transfer(rates,k,s,replace=(mode=='clocks' and alternative))
    z = L(-1j*omega)[0]
    a, da=L(mu)
    p=(1-z.real)/2
    click=1-a+mu*da
    if mode=='covariance':
        a2,da2=L(mu-1j*omega)
        joint=.5*(click-(z-a2+mu*da2).real)
        return [0. if alternative else joint-p*click]
    return [float(p),float(click)]

def acquire(c, rng):
    n=c['issues']
    rates=np.asarray(c['rates'])
    life=rng.exponential(1/rates,size=(n,len(rates)))
    order=np.argsort(life,axis=1,kind='stable')
    time=np.take_along_axis(life,order[:,c['k']-1:c['k']],axis=1)[:,0]
    ready=rng.random(n)<c['ready']
    if c['mode']=='yield':
        returned=ready & (time<=c['deadline'])
        raw={'issued':n,'all_dark':int((~ready).sum()),'late_active':int((ready & ~returned).sum()),'returned':int(returned.sum())}
        return [float(returned.mean())],raw
    if c['mode']=='heat':
        e=np.asarray(c['energies'])[order[:,:c['k']]].sum(axis=1)
        vals,cts=np.unique(e,return_counts=True)
        raw={'issued':n,'returned':n,'heat_histogram':[[float(v),int(h)] for v,h in zip(vals,cts)]}
        return [float(e.mean())],raw
    dark = rng.random(n) < np.sin(c['frequency']*time/2)**2
    click = rng.exponential(1/c['relaxation'],(n,2)).sum(axis=1)<=time
    joint=np.bincount(2*dark.astype(int)+click.astype(int),minlength=4)
    raw={'issued':n,'returned':n,'joint_counts_00_01_10_11':joint.tolist()}
    if c['mode']=='covariance':
        return [float((dark & click).mean()-dark.mean()*click.mean())],raw
    return [float(dark.mean()),float(click.mean())],raw
