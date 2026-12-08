"""Coherent energy-grid reconstruction; times are evaluators, never detector inputs."""
import numpy as np
from common import spectrum,mask
from transport import backward


def integral(c,n,kap):
    lo,hi=-3.,3.;de=(hi-lo)/n
    energies=lo+np.arange(n)*de
    k_min,k_max=c.center-c.width,c.center+c.width
    support=(energies>=-2*np.cos(k_min))&(energies<=-2*np.cos(k_max))
    k=np.arccos(-energies[support]/2)
    _,_,sites=backward(c,k,-1j*kap/2)
    spec=np.zeros((n,len(c.mark)),complex)
    spec[support]=(np.sqrt(spectrum(c,k))/(2*np.sin(k)))[:,None]*sites[:,list(c.mark)]
    # The omitted exp(-i E_min t) is a common phase and cancels in the density.
    wave=np.fft.fft(spec,axis=0)*de/np.sqrt(2*np.pi)
    t=np.fft.fftfreq(n,d=de/(2*np.pi))
    dt=2*np.pi/(hi-lo)
    local=np.sum(abs(wave)**2,axis=1)
    norm=dt*np.sum(local)
    return norm,dt*np.sum(local[abs(t)<=400])/norm
