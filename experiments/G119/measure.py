from common import ROOT, load_cases, write_rows
import numpy as np

def packet(s=1.,d=0.,b=0.):
    k=np.linspace(-16,16,801)
    z=np.exp(-((k-b)/s)**2/4-1j*k*d)
    return z/np.linalg.norm(z)

def G119(d,b):
    a,c=packet(),packet(d=d,b=b)
    direct=np.outer(a,c)
    coincidence=np.linalg.norm((direct-direct.T)/2)**2
    bunch=np.linalg.norm((direct+direct.T)/2)**2
    assert abs(coincidence+bunch-1)<1e-12
    return coincidence,dict(bunched=bunch)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=G119(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
