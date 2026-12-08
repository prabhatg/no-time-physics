from common import ROOT, load_cases, write_rows
import numpy as np

def walk(m,k):
    c,s=np.cos(m),np.sin(m)
    return np.diag(np.exp(np.array([-1j,1j])*k))@np.array([[c,-s],[s,c]])

def bands(m,k):
    ev,V=np.linalg.eig(walk(m,k))
    return V[:,np.argsort(np.angle(ev))]

def T59(m,k,action):
    q={'stop':0.,'unchanged':k,'reverse':-k}[action]
    state=bands(m,k)[:,0]
    new=bands(m,q)
    pops=abs(new.conj().T@state)**2
    return pops[1],dict(retained=pops[0],new_k=q)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=T59(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
