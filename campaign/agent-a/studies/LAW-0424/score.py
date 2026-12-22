"""Offline lab decision. y is a blind pair of complex S21 sweeps, in random order.
m0,m1 are frozen on-minus-off templates from an independent calibration.
Each text input is in GHz on the study grid with pairs of real and imaginary columns.
Use: python score.py measurements.txt templates.txt"""
from circuit import *
import sys
def load2(path):
    a=np.loadtxt(path)
    if a.shape!=(N,5) or not np.isfinite(a).all() or np.max(abs(a[:,0]-F))>1e-9:
        raise ValueError('Invalid grid or data. Mark run unresolved.')
    return (a[:,1::2]+1j*a[:,2::2]).T
def scores(y,t):
    return [projection(d,t) for d in [y[1]-y[0],y[0]-y[1]]]
if __name__=='__main__':
    if len(sys.argv)==3:
        y,t=map(load2,sys.argv[1:])
        if not norm(t[1]-t[0])>0:raise ValueError('Degenerate templates')
        for j,x in enumerate(scores(y,t)):
            print('if off is row',j,'projection',x,'call','crossed' if x>0 else 'straight' if x<0 else 'unresolved')
    else:
        for l in (100,200):
            p=line(l)
            t=templates(p,True)
            for b in (0,1):
                y=[s[:,1,0] for s in pair(p,b,True)]
                for swap in (0,1):
                    z=scores(y[::-1] if swap else y,t)[swap]
                    assert (z>0)==b
                    print('smoke test',l,b,swap,fmt(z))
