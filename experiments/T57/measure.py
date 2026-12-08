from common import ROOT, load_cases, write_rows
import numpy as np

def walk(m,k):
    c,s=np.cos(m),np.sin(m)
    return np.diag(np.exp(np.array([-1j,1j])*k))@np.array([[c,-s],[s,c]])

def bands(m,k):
    ev,V=np.linalg.eig(walk(m,k))
    return V[:,np.argsort(np.angle(ev))]

def T57(m,k,n):
    V=bands(m,k)
    initial=np.sum(V,axis=1)/np.sqrt(2)
    state=initial.copy()
    for _ in range(n):
        state=walk(m,k)@state
    return abs(np.vdot(initial,state))**2,dict(norm=np.linalg.norm(state)**2)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=T57(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
