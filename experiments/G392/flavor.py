"""Three active flavors. Trace-subtracted forward potentials and a vacuum mass phase."""
from math import sin,cos
import numpy as np
from scipy.linalg import expm

def pmns(delta, rows):
    a,b,c = .61,.28,.80
    s12,s13,s23 = map(sin,(a,b,c))
    c12,c13,c23 = map(cos,(a,b,c))
    e = np.exp(1j*delta)
    if rows:
        return np.array([[c12*c13,s12*c13,s13/e],
            [-s12*c23-c12*s23*s13*e, c12*c23-s12*s23*s13*e,s23*c13],
            [s12*s23-c12*c23*s13*e,-c12*s23-s12*c23*s13*e,c23*c13]])
    r12 = np.array([[c12,s12,0],[-s12,c12,0],[0,0,1]])
    r13 = np.array([[c13,0,s13/e],[0,1,0],[-s13*e,0,c13]])
    r23 = np.array([[1,0,0],[0,c23,s23],[0,-s23,c23]])
    return r23@r13@r12

def amplitudes(layers, energy, mode, anti=False, explicit=False,delta=1.12):
    d = delta*(-1 if anti else 1)
    u = pmns(d,explicit)
    hv = (u*np.array([0,.27,1.37]))@u.conj().T
    state = np.eye(3,dtype=complex)
    for density,duration in layers:
        # E is energy in units of the calibration line. Each phase is in radians.
        scale_v = 1 if mode=='flat-vacuum' else 1/energy
        scale_m = 1/energy if mode=='whole-phase' else 1
        if anti and mode!='same-sign':
            scale_m *= -1
        h = scale_v*hv + np.diag([scale_m*density,0,0])
        if explicit:
            step = expm(-1j*duration*h)
        else:
            vals,vec = np.linalg.eigh(h)
            step = (vec*np.exp(-1j*duration*vals))@vec.conj().T
        state = step@state
    assert np.max(abs(state.conj().T@state-np.eye(3)))<1.e-11
    return state

def read(layers,energy,channel,mode='standard',explicit=False):
    def prob(anti=False):
        return abs(amplitudes(layers,energy,mode,anti,explicit)[1,0])**2
    if channel=='energy':
        return float(prob())
    if channel=='matter_cp':
        return float(prob(False)-prob(True))
    if channel=='tau':
        return float(abs(amplitudes(layers,energy,mode,False,explicit)[2,0])**2)
    raise ValueError(channel)
