from common import ROOT, load_cases, write_rows
import numpy as np
from scipy.linalg import svdvals

def gap(M,r):
    block=r*np.eye(M)+np.eye(M,k=-1)
    return 2*min(svdvals(block))

def T61(M,r):
    return gap(M,r),2*(1-r*r)*r**M/(1-r**(2*M))

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=T61(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
