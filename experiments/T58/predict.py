from common import ROOT, load_cases, write_rows
import numpy as np

def omega(m,k):
    return np.arccos(np.cos(m)*np.cos(k))

def momentum(m,v):
    return np.arcsin(v*np.tan(m)/np.sqrt(1-v*v))

def T58(m,x):
    v=x/40
    k=momentum(m,v)
    return (omega(m,k)-k*v)/m,np.sqrt(1-v*v)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=T58(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
