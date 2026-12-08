from common import ROOT, load_cases, write_rows, calibration
import numpy as np

def packet(s=1.,d=0.,b=0.):
    k=np.linspace(-16,16,801)
    z=np.exp(-((k-b)/s)**2/4-1j*k*d)
    return z/np.linalg.norm(z)

def T55(d,f):
    p=calibration()
    source=np.sqrt(1-p)
    field=np.sqrt(p)*packet(d=d)*np.exp(1j*f)
    basis=packet()
    bright=np.vdot(basis,field)
    bypass=field-bright*basis
    final_source=np.sqrt(1-p)*source-np.sqrt(p)*bright
    final_field=(np.sqrt(p)*source+np.sqrt(1-p)*bright)*basis+bypass
    remain=abs(final_source)**2
    escaped=np.linalg.norm(final_field)**2
    assert abs(remain+escaped-1)<1e-12
    return remain,dict(field=escaped,orthogonal=np.linalg.norm(bypass)**2)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=T55(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
