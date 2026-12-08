from common import ROOT, load_cases, write_rows
import numpy as np

def walk(m,k):
    c,s=np.cos(m),np.sin(m)
    return np.diag(np.exp(np.array([-1j,1j])*k))@np.array([[c,-s],[s,c]])

def bands(m,k):
    ev,V=np.linalg.eig(walk(m,k))
    return V[:,np.argsort(np.angle(ev))]

def center_k(m,v):
    # Solve for the packet center independently by differentiating the eigenphase.
    from scipy.optimize import brentq
    def phase(k):
        return -min(np.angle(np.linalg.eigvals(walk(m,k))))
    h=1e-5
    return brentq(lambda k:(phase(k+h)-phase(k-h))/(2*h)-v,-1.5,1.5)

def packet_moments(m,k,w):
    size=1024
    wave_numbers=2*np.pi*np.fft.fftfreq(size)
    seed=np.array([1,1j])/np.sqrt(2)
    spectral=[]
    for u in wave_numbers:
        vec=bands(m,u)[:,0]
        delta=(u-k+np.pi)%(2*np.pi)-np.pi
        spectral.append(vec*np.vdot(vec,seed)/max(abs(np.vdot(vec,seed)),1e-14)*np.exp(-0.25*(delta/w)**2))
    psi=np.fft.fftshift(np.fft.ifft(spectral,axis=0),axes=0)
    psi/=np.linalg.norm(psi)
    x=np.arange(size)-size//2
    read={}
    C=walk(m,0.).real
    for layer in range(33):
        if layer in [0,16,32]:
            prob=np.sum(abs(psi)**2,axis=1)
            mean=x@prob
            assert max(prob[:2].sum(),prob[-2:].sum())<1e-12
            read[layer]=(mean,(x-mean)**2@prob)
        psi=psi@C.T
        psi[:,0]=np.roll(psi[:,0],1)
        psi[:,1]=np.roll(psi[:,1],-1)
    return read

def G122(m,v,w):
    r=packet_moments(m,center_k(m,v),w)
    a,b,c=[r[i][1] for i in [0,16,32]]
    return (c-2*b+a)/(2*16**2),dict(var0=a,var16=b,var32=c)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=G122(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
