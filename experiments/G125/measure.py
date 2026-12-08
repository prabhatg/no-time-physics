from common import ROOT, load_cases, write_rows, scale_setting
import numpy as np
from scipy.linalg import eigh_tridiagonal

def spectrum(n,a,b):
    return eigh_tridiagonal(np.zeros(n),np.resize([a,b],n-1))

def G125(M,r):
    # The scale is a preparation setting computed from the frozen design.
    b=scale_setting(M,r)
    e,V=spectrum(2*M,b*r,b)
    e0,_=spectrum(2*M,.55,1.)
    measured_gap=e[M]-e[M-1]
    target=e0[M]-e0[M-1]
    assert abs(measured_gap-target)<1e-10
    # Route two directed null rails with a local reversal at the end.
    site,step,count=0,1,0
    while count==0 or site!=0:
        site+=step
        count+=1
        if site==2*M-1:step=-1
    assert count==2*(2*M-1)
    return V[0]**2@e**2,dict(scale=b,echo=count,gap=measured_gap,target_gap=target)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=G125(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
