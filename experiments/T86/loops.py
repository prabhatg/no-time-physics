"""Finite-volume character-basis compact-gauge loops, in electric-gap units."""
import numpy as np
from scipy.linalg import eigh, expm
from scipy.optimize import brentq

def character_shift(group, cut):
    if group == "U1":
        states = list(range(-cut, cut+1))
        neighbors = lambda q: [q+1]
        energy = lambda q: q*q
        vac = states.index(0)
    else:
        states = [(p,n-p) for n in range(cut+1) for p in range(n+1)]
        neighbors = lambda state: [(state[0]+1, state[1]), (state[0]-1, state[1]+1),
                                   (state[0], state[1]-1)]
        energy = lambda state: (state[0]**2+state[1]**2+state[0]*state[1]+3*sum(state))/4
        vac = 0
    index = {state:i for i,state in enumerate(states)}
    shift = np.zeros((len(states),len(states)))
    for col,state in enumerate(states):
        for s in neighbors(state):
            if s in index:
                shift[index[s],col] += 1
    return states, np.array([energy(s) for s in states]), shift, vac

class Loop:
    def __init__(self, group, coupling, cut):
        _, electric, shift, self.vac = character_shift(group, cut)
        self.H = np.diag(electric) - coupling*(shift+shift.T)/2
        self.e, u = eigh(self.H)
        self.weight = abs(u[self.vac])**2

    def vacuum(self, s):
        return abs(np.dot(self.weight, np.exp(-1j*self.e*s)))**2

    def direct(self, s):
        return abs(expm(-1j*s*self.H)[self.vac,self.vac])**2

def crossing_bounds(loop, target):
    lo, ylo = 0.0, loop.vacuum(0.0)-target
    bounds = []
    for hi in np.arange(.02, 30.001, .02):
        yhi = loop.vacuum(hi)-target
        if ylo*yhi <= 0:
            bounds.append((lo,hi))
            if len(bounds) == 2:
                break
        lo, ylo = hi, yhi
    return bounds

def hit(loop, target, bound, direct=False):
    f = loop.direct if direct else loop.vacuum
    return brentq(lambda s:f(s)-target,*bound,xtol=5e-15)

def weyl_check():
    """Character inner products from SU(3) eigenangles and Weyl measure."""
    states, _, shifts, _ = character_shift("SU3",3)
    t1,t2 = np.meshgrid(2*np.pi*np.arange(19)/19, 2*np.pi*np.arange(19)/19)
    z = np.exp(1j*np.stack([t1.ravel(), t2.ravel(), -t1.ravel()-t2.ravel()], axis=1))
    # Weight*conjugate(character)*character reduces to products of alternants.
    numerators = []
    for p,q in states:
        powers = np.array([p+q+2,q+1,0])
        numerators.append(np.linalg.det(z[:,:,None]**powers[None,None,:]))
    a = np.asarray(numerators)
    quadrature = a.conj()@(z.sum(axis=1)[None,:]*a).T/(6*z.shape[0])
    tested = [i for i,(p,q) in enumerate(states) if p+q<=2]
    return abs(quadrature[:,tested]-shifts[:,tested]).max()
