"""Audit all 96 setting/mask rows with full spin projectors and local replacements."""
from spin_ops import np, casimir, top, projector
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import csv

def kept(rho,dims,keep):
    n=len(dims)
    first=list(keep)
    order=first+[i for i in range(n) if i not in first]
    h=int(np.prod([dims[i] for i in first]))
    l=len(rho)//h
    return np.trace(rho.reshape(dims*2).transpose(order+[i+n for i in order])
                    .reshape(h,l,h,l),axis1=1,axis2=3)

@lru_cache(None)
def reduced(mask):
    sites=[i for i,c in enumerate(mask) if c=='0']
    old=kept(B,(2,)*4,sites)
    aux=2**(4-len(sites))
    rho=np.kron(old,np.eye(aux)/aux)
    rev=list(np.argsort(sites+[i for i in range(4) if i not in sites]))
    return rho.reshape((2,)*8).transpose(rev+[i+4 for i in rev]).reshape(16,16)

B=top((2,)*4)/16
with open('masks.csv') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==96
largest=0.
for n in (1,2):
    dims=(3,)*n+(2,)*4
    A=top((3,)*n)/(3**n)
    gate=projector(np.linalg.eigh(casimir(dims,range(len(dims)))),0)
    # Verify every proper B subset before the joint gate.
    average={}
    for arm in sorted({x['arm'] for x in rows}):
        avg=np.zeros((16,16))
        for x in rows:
            if x['arm']!=arm or int(x['n'])!=n:
                continue
            mask=x['mask']
            applied=mask[:3]+'0' if arm.endswith('slip') else mask
            assert x['exchanges']==applied
            rho=reduced(applied)
            avg+=float(Q(x['mass']))*rho
            joint=np.kron(A,rho)
            for actual,col in [(np.trace(joint),'arrived'),(np.sum(gate*joint.T),'hit')]:
                err=abs(actual-float(Q(x[col])))
                assert np.isfinite(err) and err<1e-11,(arm,n,mask,col,actual)
                largest=max(largest,err)
        average[arm]=avg
    for u,v in [('even','odd'),('even','fair'),('even_slip','odd_slip')]:
        for p in range(1,4):
            for sites in combinations(range(4),p):
                assert np.max(np.abs(kept(average[u]-average[v],(2,)*4,sites)))<1e-11
    assert np.max(np.abs(average['even']-average['odd']))>1e-6
    assert np.max(np.abs(average['even_slip']-average['odd_slip']))<1e-11
print('All 96 density matrix rows and proper subsets verified. Maximum absolute error',largest)
