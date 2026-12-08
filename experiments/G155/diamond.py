"""Generate anonymous Poisson points in a causal interval in 1+1 FLRW."""
import numpy as np

def scale(t,b,law):
    if law=='linear':
        return 1+b*t
    if law=='exponential':
        return np.exp(np.log1p(b)*t)
    raise ValueError(law)

def eta(t,b,law):
    if b==0:
        return t
    if law=='linear':
        return np.log1p(b*t)/b
    if law=='exponential':
        H=np.log1p(b)
        return -np.expm1(-H*t)/H
    raise ValueError(law)

def cosmic(conformal,b,law):
    if b==0:
        return conformal
    if law=='linear':
        return np.expm1(b*conformal)/b
    if law=='exponential':
        H=np.log1p(b)
        return -np.log1p(-H*conformal)/H
    raise ValueError(law)

def sprinkle(rng,rho,b,law):
    """Exact independent thinning of a bounding rectangle. No time grid."""
    chi=eta(1.,b,law)
    proposals=rng.poisson(rho*chi*(1+b))
    t=rng.random(proposals)
    x=chi*(rng.random(proposals)-.5)
    y=eta(t,b,law)
    width=np.minimum(y,chi-y)
    accepted=(abs(x)<width)&(rng.random(proposals)*(1+b)<scale(t,b,law))
    return y[accepted],x[accepted]
