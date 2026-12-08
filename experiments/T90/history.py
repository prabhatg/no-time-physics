"""Prescribed scale factors from G144 plus an endpoint-slope-matched bump."""
import numpy as np

def scale(t, b, history):
    if history == 'linear':
        return 1+b*t
    if history == 'exponential':
        return np.exp(np.log1p(b)*t)
    if history == 'bump':
        return 1+b*t+0.8*b*t**2*(1-t)**2
    raise ValueError(history)

def slope(t, b, history):
    if history == 'exponential':
        return np.log1p(b)*scale(t,b,history)
    if history == 'bump':
        return b+1.6*b*t*(1-t)*(1-2*t)
    if history == 'linear':
        return b
    raise ValueError(history)
