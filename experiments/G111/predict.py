"""Eliminate matter bits using Gauss's law and diagonalize only electric-link configurations."""
from common import load,write
import numpy as np,sys
def solve(L,m,t,ext):
    cfgs=np.arange(1<<L)
    links=((cfgs[:,None]>>np.arange(L))&1)
    charges=np.pad(links,((0,0),(1,0)))^np.pad(links,((0,0),(0,1)))
    charges[:,[0,-1]]^=ext
    e=links.sum(axis=1); n=charges.sum(axis=1)
    H=np.diag((e+m*n).astype(float))
    for link in range(L):H[cfgs,cfgs^(1<<link)]-=t
    en,vec=np.linalg.eigh(H);w=np.square(vec[:,0]); ef=float(w@e); nm=float(w@n)
    return en[0],ef,nm,en[0]-ef-m*nm
def run(out):
    rows=[]
    for m in load()['masses']:
        for t in load()['hops']:
            for L in load()['lengths']:
                base=solve(L,m,t,0)[0]; en,ef,nm,k=solve(L,m,t,1)
                rows.append(dict(L=str(L),m=str(m),t=str(t),vacuum=base,charged=en,potential=en-base,electric=ef,matter_count=nm,kinetic=k,gauss_error=0,echo=2*L))
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
