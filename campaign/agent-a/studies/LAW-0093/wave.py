"""Timed packet. n=0..L-1 plus one pendant at index zero of the matrix."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from predict import guide
for L in (256,512,1024):
    n=np.arange(L)
    k0=np.arccos(-.2)
    # Keep spatial width fixed in the two larger boxes.
    psi=np.exp(-((n-L*.45)/32)**2/4-1j*k0*n)
    psi/=np.linalg.norm(psi)
    tau=.9*L/(2*np.sin(k0))
    def timed(u):
        e,V=eigh_tridiagonal(np.zeros(L+1),np.r_[np.sqrt(u),-np.ones(L-1)])
        return V@((V.T@np.r_[0,psi])*np.exp(-1j*e*tau))
    bare=timed(0)
    k=-np.fft.fftfreq(8192)*2*np.pi
    w=abs(np.fft.fft(psi,8192))**2/8192
    keep=(k>0)&(k<np.pi)
    for u in (1,.25):
        out=timed(u)
        A=np.vdot(bare,out)
        B=sum(q*guide(-2*np.cos(t),u,0) for t,q in zip(k[keep],w[keep]))
        print(L,u,'time',tau,'timed',A,'spectral',B,'abs',abs(A-B),'unaccepted input',1-sum(w[keep]),'pendant end',abs(out[0])**2)
        if L>=512: assert abs(A-B)<.01
