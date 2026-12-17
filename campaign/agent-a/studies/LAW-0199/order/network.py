"""Exact finite-field witnesses. A nonzero residue implies nonzero over Q(i)."""
from geometry import geometry
from shared import get,covers
import numpy as np
import json
def transfer(C,F,num,den):
    n=len(C)
    assert not np.tril(C).any()
    X=np.eye(n,dtype=np.int64)
    Y=np.zeros_like(X)
    scale=num*pow(1024*5*den,-1,F)%F
    assert 1024*F<2**62 and 7*F**2<2**63
    for j in range(n):
        links=np.flatnonzero(C[:,j])
        if links.size:
            x=X[links].sum(axis=0)%F
            y=Y[links].sum(axis=0)%F
            X[j]+=((3*x+4*y)*scale)%F
            Y[j]+=((3*y-4*x)*scale)%F
    return X,Y
def bits(vals,k,sgn):
    A,B,C,D=vals
    y=B if sgn==1 else C
    def ok(a,b):
        return int(a*b>0 and 9**k*2**(k//2)*b<=10**k*a<=11**k*2**(k//2)*b)
    p,q=ok(A,y),ok(y,D)
    return (p,q,p*q)
totals={str((k,s)):np.zeros(3,dtype=int) for k in (1,2) for s in (1,-1)}
evidence=[]
for d in [2,4]:
    for n in [128,256,512,1024]:
        coords,R=get(d,n,0)
        C=covers(R)
        F=1000000007
        residues=[]
        for num,den in [(1,1),(3,5)]:
            X,Y=transfer(C,F,num,den)
            support=(X!=0)&(Y!=0)
            bad=R.T & ~support
            assert not bad.any(),(d,n,np.argwhere(bad)[:10])
            assert not ((X!=0)|(Y!=0))[~R.T & ~np.eye(n,dtype=bool)].any()
            assert np.all(X.diagonal()==1) and np.all(Y.diagonal()==0)
            # Compression for comparison. The independent checker recomputes every support.
            residues.append([int(X.sum()%F),int(Y.sum()%F)])
        masks=geometry(d,n)
        counts=list(map(len,masks))
        pairs=[int(R[np.ix_(list(m),list(m))].sum()) for m in masks]
        for k,v in enumerate([counts,pairs],1):
            for s in [1,-1]:
                totals[str((k,s))]+=bits(v,k*d,s)
        witness=dict(d=d,n=n,edges=int(C.sum()),reach=int(R.sum()),
            inmax=int(C.sum(0).max()),outmax=int(C.sum(1).max()),residues=residues,
            counts=counts,pairs=pairs)
        evidence.append(witness)
        print(d,n,witness['edges'],witness['reach'],witness['inmax'],witness['outmax'],counts,pairs)
print('multiplicity, orientation : duration radar joint')
for k,v in totals.items():print(k,*v)
with open('witness.json','w') as f:
    json.dump([evidence,{k:v.tolist() for k,v in totals.items()}],f,indent=1)
    f.write('\n')
