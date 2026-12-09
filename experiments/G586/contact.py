"""Dimensionless finite spin source at one balanced interferometer contact."""
import numpy as np

def analytic(j,m,theta,visibility=1.,phi=0.):
    """Closed Clebsch-Gordan amplitudes in the initial source m basis."""
    d=2*j+1
    p=(1+np.cos(theta))/2
    out=[]
    for a,w in ((1,p),(-1,1-p)):
        stay=(1+2*a*m)/d
        kick=np.sqrt(max(0.,1-stay**2))
        for dm,amp,ref in [(0,stay,1),(a,kick,0)]:
            for port in (0,1):
                weight=(ref**2+amp**2+2*(-1)**port*ref*amp*visibility*np.cos(phi))/4
                out.append((m+dm,port,w*weight))
    return out

def bench(j,theta,visibility=1.,phi=0.):
    """Numerically diagonalize total spin squared, assemble the two arms,
    project the output on port and source, trace the outgoing spin."""
    levels=np.arange(-j,j+1)
    ladder=np.diag(np.sqrt(j*(j+1)-levels[:-1]*(levels[:-1]+1)),k=-1)
    ops=[(ladder+ladder.T)/2,(ladder-ladder.T)/(2j),np.diag(levels)]
    sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    h=sum(np.kron(s,o) for s,o in zip(sig,ops))
    vals,vec=np.linalg.eigh(h)
    u=(vec*np.where(vals>0,1.,-1.))@vec.conj().T
    D=len(levels); answer={}
    for idx,m in enumerate(levels):
        src=np.eye(D)[:,idx]; incoming=np.kron([np.cos(theta/2),np.sin(theta/2)],src)
        scattered=u@incoming
        rows=[]
        for port in (0,1):
            inten=(visibility*abs(incoming+(-1)**port*np.exp(1j*phi)*scattered)**2+
                   (1-visibility)*(abs(incoming)**2+abs(scattered)**2))/4
            for n,p in enumerate(inten.reshape(2,D).sum(axis=0)):
                if p>1e-15: rows.append((levels[n],port,p))
        answer[m]=rows
    return answer
