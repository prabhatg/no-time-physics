from common import ROOT, load_cases, write_rows
import numpy as np

def packet(s=1.,d=0.,b=0.):
    k=np.linspace(-16,16,801)
    z=np.exp(-((k-b)/s)**2/4-1j*k*d)
    return z/np.linalg.norm(z)

def T56(d,f,h):
    a,c=packet(),np.exp(1j*f)*packet(d=d)
    joints=[np.linalg.norm((a+sign*c)/(2*np.sqrt(2)))**2 for sign in [-1,1]]
    dark=[np.linalg.norm((a-sign*c)/(2*np.sqrt(2)))**2 for sign in [-1,1]]
    idx=[-1,1].index(h) if h else None
    bright=sum(joints) if h==0 else joints[idx]
    selected=bright+(sum(dark) if h==0 else dark[idx])
    return bright/selected,dict(joint_bright=bright,accepted=selected)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=T56(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
