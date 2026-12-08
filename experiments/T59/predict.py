from common import ROOT, load_cases, write_rows
import numpy as np

def omega(m,k):
    return np.arccos(np.cos(m)*np.cos(k))

def T59(m,k,action):
    q={'stop':0.,'unchanged':k,'reverse':-k}[action]
    def axis(p):
        return np.array([-np.sin(p)*np.sin(m),np.cos(p)*np.sin(m),np.sin(p)*np.cos(m)])/np.sin(omega(m,p))
    return (1-np.dot(axis(k),axis(q)))/2,0.

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=T59(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
