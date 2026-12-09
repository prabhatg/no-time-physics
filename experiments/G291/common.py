from itertools import product
import math
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

H=14.
CHI=1.0592833460160171
def cases():
    return product((.78,1.83),(.0,.11),(.40,.72),(.055,.19))
def flight(case,numeric=False,instant=False):
    length,velocity,threshold,bank=case
    returned=0.; polls=0; caught=0
    while returned<H-1e-9:
        if numeric:
            # The carrier intersects the retreating mirror then the home surface.
            hit=brentq(lambda t:(t-returned)-(length+velocity*t),returned,100.)
            t=brentq(lambda u:(length+velocity*hit)-(u-hit),hit,200.)
        else:
            t=(2*length+(1+velocity)*returned)/(1-velocity)
        if t>H:break
        returned=t
        if bank<.04-1e-12:break
        bank-=.04;polls+=1
        if (instant or math.exp(-.31*t)<=threshold) and bank>=.025-1e-12:
            bank-=.025;caught=1;break
    stop=returned if caught else H
    return stop,polls,caught,bank

def schedules():
    # Two source routes and two latch settings, shared across sector instruments.
    for L,gate in product((.78,1.83),(.4,.72)):
        yield (L,.11,gate,.19)

def name(*params):
    return '/'.join(format(x,'.6g') if isinstance(x,float) else str(x) for x in params)
def angular(t,k=1.2):
    area=t+math.expm1(-k*t)/k
    return np.array([.73*t+.22*area,.51*t-.16*area])
def advance(deriv,t,y):
    if t==0:return np.asarray(y)
    sol=solve_ivp(deriv,(0,t),np.array(y),rtol=2e-10,atol=2e-12,method='DOP853')
    if not sol.success:raise ValueError(sol.message)
    return sol.y[:,-1]

def angles(t):return angular(t,1.2)
def contacts():
    for L,gate in product((.67,1.31,2.04),(.38,.69)):
        yield (L,.09,gate,.19)
def yield_values(case,values,tolerance=.01):
    for k,v in values.items():yield case,k,float(v),tolerance
