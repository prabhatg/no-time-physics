"""The hidden matter apparatus: retarded response of weighted intermediate events."""
import numpy as np


def chain_sum(points, top, masses, jacobians, intensity):
    """Fenwick sums compute weighted chains. Columns can carry different media."""
    inside=points[np.all((points>top[0])&(points<top[1]),axis=1)]
    if len(inside)==0:return .5*np.ones(len(masses))
    inside=inside[np.argsort(inside[:,0])]
    ranks=1+np.argsort(np.argsort(inside[:,1]))
    weights=np.array([-(np.asarray(m(inside) if callable(m) else m)**2)*J(inside)/(4*intensity)
                      for m,J in zip(masses,jacobians)]).T
    n=len(inside); accum=np.zeros((n+1,len(masses)));total=np.zeros(len(masses))
    for j,r in enumerate(ranks):
        prefix=np.ones(len(masses)); pos=int(r-1)
        while pos:
            prefix+=accum[pos];pos-=pos & -pos
        term=weights[j]*prefix;total+=term;pos=int(r)
        while pos<=n:
            accum[pos]+=term;pos+=pos & -pos
    return .5*(1+total)


def density(alpha,beta=None):
    beta=alpha if beta is None else beta
    return lambda p:(1-alpha+2*alpha*p[:,0])*(1-beta+2*beta*p[:,1])
