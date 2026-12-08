from common import ROOT, load_cases, write_rows
import numpy as np

def packet(s=1.,d=0.,b=0.):
    k=np.linspace(-16,16,801)
    z=np.exp(-((k-b)/s)**2/4-1j*k*d)
    return z/np.linalg.norm(z)

def G118(s,d):
    state=packet(s,d)
    retained=np.vdot(packet(s),state)*packet(s)
    val=np.vdot(retained,retained).real
    return val,dict(bypass=np.linalg.norm(state-retained)**2)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=G118(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
