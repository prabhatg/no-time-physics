from common import ROOT, load_cases, write_rows
import numpy as np
from scipy.linalg import svdvals

def gap(M,r):
    block=r*np.eye(M)+np.eye(M,k=-1)
    return 2*min(svdvals(block))

def G125(M,r):
    b=gap(M,.55)/gap(M,r)
    return (b*r)**2,.55**2

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=G125(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
