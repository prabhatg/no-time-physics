from common import ROOT, load_cases, write_rows
import numpy as np

def G124(M,r):
    return M*np.log(r)/np.log(.75),M

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=G124(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
