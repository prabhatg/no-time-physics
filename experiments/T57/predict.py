from common import ROOT, load_cases, write_rows
import numpy as np

def omega(m,k):
    return np.arccos(np.cos(m)*np.cos(k))

def T57(m,k,n):
    return np.cos(n*omega(m,k))**2,np.cos(n*np.hypot(m,k))**2

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=T57(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
