"""Momentum-space secular equation for a single-site attractive contact."""
from scipy.optimize import brentq
import numpy as np
def ground(L,J,U,K=0):
    eps=-4*J*np.cos(K/2)*np.cos(2*np.pi*np.arange(L)/L)
    if U==0:return min(eps),np.ones(L)/np.sqrt(L)
    energy=brentq(lambda E:U*np.mean(1/(eps-E))-1,min(eps)-U-1,min(eps)-1e-13,xtol=1e-14)
    momentum=1/(eps-energy)
    pos=np.fft.ifft(momentum).real
    return energy,pos/np.linalg.norm(pos)
