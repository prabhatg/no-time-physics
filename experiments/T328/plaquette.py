"""Finite one-plaquette SU(3) dynamics in an orthonormal character basis."""
from functools import lru_cache
from itertools import permutations
import numpy as np
from scipy.linalg import expm

@lru_cache(None)
def reps(cap):
    if cap == 0:  # legacy four-character subspace
        return ((0,0),(1,0),(0,1),(1,1))
    return tuple((d-q,q) for d in range(cap+1) for q in range(d+1))

@lru_cache(None)
def operators(cap, weyl=False):
    basis = reps(cap)
    casimir = np.array([(p*p+q*q+p*q+3*(p+q))/3 for p,q in basis])
    if not weyl:
        m = np.zeros((len(basis),len(basis)))
        for col,(p,q) in enumerate(basis):
            for target in [(p+1,q),(p-1,q+1),(p,q-1)]:
                if target in basis:
                    m[basis.index(target),col] = 1.
        return casimir,m
    # Weyl integration against |Delta|^2 cancels the character denominators.
    # Use a mesh finer than twice the bandwidth of the two alternants and trace.
    order = 4*max(cap,2)+17
    u,v = np.indices((order,order)).reshape(2,-1)*2*np.pi/order
    phases = np.array([u,v,-u-v])
    cols = []
    for p,q in basis:
        indices = [p+q+2,q+1,0]
        col = 0.
        for perm in permutations(range(3)):
            swaps = sum(perm[a]>perm[b] for a in range(3) for b in range(a+1,3))
            freq = np.array([indices[k] for k in perm])
            col += (-1)**swaps*np.exp(1j*(freq @ phases))
        cols.append(col)
    a = np.column_stack(cols)
    weight = 1/(6*order**2)
    assert np.max(abs((a.conj().T @ a)*weight - np.eye(len(basis)))) < 2e-12
    m = (a.conj().T @ (a*np.exp(1j*phases).sum(axis=0)[:,None]))*weight
    return casimir,m

def propagate(cap, pulses, channel, alt=False, kappa=.40):
    labels = reps(cap)
    c2,m = operators(cap,alt)
    state = np.zeros(len(c2),dtype=complex)
    state[0] = 1
    port_work = 0.
    hprev = np.diag(kappa*c2)
    for j,(beta,phi,duration) in enumerate(pulses):
        u = np.exp(1j*phi)*m
        h = np.diag(kappa*c2) - .5*beta*(u+u.conj().T)
        port_work += np.vdot(state,(h-hprev)@state).real
        if alt:
            state = expm(-1j*duration*h)@state
        else:
            vals,vec = np.linalg.eigh(h)
            state = vec @ (np.exp(-1j*duration*vals)*(vec.conj().T@state))
        hprev = h
    probs = abs(state)**2
    electric = float(kappa*c2@probs)
    port_work += np.vdot(state,(np.diag(kappa*c2)-hprev)@state).real
    assert abs(probs.sum()-1)<2e-11
    assert abs(electric-port_work)<2e-10
    if channel == 'sextet':
        return float(sum(p for p,k in zip(probs,labels) if k in [(2,0),(0,2)]))
    if channel == 'work':
        return float(port_work)
    if channel == 'ramsey':
        # An auxiliary qubit couples for one unit of supplied time to Casimir
        # on its |1> arm. Its +y/-y readout equals Im <exp(-i k C2)>.
        return float(np.imag(probs@np.exp(-1j*kappa*c2)))
    if channel == 'imaginary_loop':
        return float(np.vdot(state,m@state).imag/3)
    if channel == 'vacuum':
        return float(probs[0])
    raise ValueError(channel)
