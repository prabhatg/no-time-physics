"""Independent check by column elimination on the actual sparse skew matrix."""
from shared import get
from pathlib import Path
import numpy as np
p=65537
assert all(p%k for k in range(2,257))
def independent(indices):
    basis={}
    for i in indices:
        col=cols[i].copy()
        while col:
            k=min(col)
            if k not in basis:
                t=pow(col[k],-1,p)
                basis[k]={j:a*t%p for j,a in col.items()}
                break
            b=col[k]
            for j,x in basis[k].items():
                v=(col.get(j,0)-x*b)%p
                if v:col[j]=v
                else:col.pop(j,None)
        else:return False
    return True
for n,line in zip((128,256,512,1024),Path('rank.log').read_text().splitlines(),strict=True):
    N,size,rem,k,l,z,batch=map(int,line.split())
    assert N==n and z==0
    _,R=get(4,n,0)
    cols=[{} for _ in range(n)]
    for i,j in zip(*np.where(R)):
        if not (R[i]&R[:,j]).any():
            cols[j][int(i)]=1
            cols[i][int(j)]=-1
    J={i for i,c in enumerate(cols) if len(set(c.values()))==2}
    A={i for i in J if independent([i]+sorted(cols[i]))}
    edges={(i,j) for i in range(n) for j in cols[i] if i<j}
    eliminated={(i,j) for i,j in edges if i in A or j in A}
    assert len(eliminated)==k and len(J)==size and len(A)==batch and len(J-A)==rem
    assert all((i,j) in eliminated for i,j in edges if i in J and j in J)
    assert sum(len(set(cols[i])-A) for i in J-A)==l
    # Nonzero projector on an isolated basis vector has zero compressed divergence.
    h=next(i for i in range(n) if not cols[i])
    assert all(h not in c for c in cols)
    print(n,'all interior-interior weights forced zero',sum(i in J and j in J for i,j in edges),'exception',sorted(J-A))
