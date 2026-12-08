"""Inference from order moments and the calibration response. No embedding access."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import j0
from d01_reader import read


def order_moments(g,ordinary,source,end,a,b):
    r=read(g,ordinary,source,end,a,b); n=r['n']
    if r['value'] is None:raise ValueError('Unresolved order-only geometry')
    d=r['value']**2*(1 if r['kind']=='timelike' else -1)
    p=((g.past[a]&ordinary).bit_count()+(g.past[b]&ordinary).bit_count())/n
    f=((g.future[a]&ordinary).bit_count()+(g.future[b]&ordinary).bit_count())/n
    return np.array([d,p,2+p-f])


def signed_area(moment,theta):
    d,p,s=moment
    return d*((1-theta)**2+theta*(1-theta)*s+theta**2*(2*p-d))


def field(moment,theta,mass):
    return .5*j0(mass*np.sqrt(signed_area(moment,theta)))


def fit(moment,observed,mass):
    lo=field(moment,0.,mass);hi=field(moment,1.,mass)
    assert lo<hi and mass*np.sqrt(signed_area(moment,0.))<3.83
    if observed<lo:return 0.,'lower'
    if observed>hi:return 1.,'upper'
    return brentq(lambda t:field(moment,t,mass)-observed,0.,1.),'inside'
