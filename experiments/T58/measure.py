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

def T58(m,x):
    v=x/40
    k=center_k(m,v)
    initial=bands(m,k)[:,0]
    state=initial.copy()
    phases=[]
    last=1.
    for layer in range(1,41):
        state=walk(m,k)@state
        pos=(x*layer)//40
        signal=np.vdot(initial,state)*np.exp(1j*k*pos)
        phases.append(-np.angle(signal/last))
        last=signal
    # Rest frequency is measured by a separate single-step band preparation.
    ref=bands(m,0)[:,0]
    rest=-np.angle(np.vdot(ref,walk(m,0)@ref))
    return sum(phases)/(40*rest),dict(k=k,rest=rest,phase=sum(phases),max_increment=max(map(abs,phases)))

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=T58(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
