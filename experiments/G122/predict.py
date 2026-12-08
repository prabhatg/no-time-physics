from common import ROOT, load_cases, write_rows
import numpy as np
from numpy.polynomial.hermite import hermgauss

def omega(m,k):
    return np.arccos(np.cos(m)*np.cos(k))

def vg(m,k):
    return np.cos(m)*np.sin(k)/np.sin(omega(m,k))

def momentum(m,v):
    return np.arcsin(v*np.tan(m)/np.sqrt(1-v*v))

def average(f,k,w):
    x,weights=hermgauss(100)
    return np.dot(weights,f(k+np.sqrt(2)*w*x))/np.sqrt(np.pi)

def G122(m,v,w):
    k=momentum(m,v)
    speed=average(lambda u:vg(m,u),k,w)
    return average(lambda u:(vg(m,u)-speed)**2,k,w),0.

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=G122(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
