"""Post-score exact rational support of the readout, including vanishing entries."""
from fractions import Fraction as Q
from pathlib import Path
import sys
import numpy as np
from local_predict import indices,construct

def correction(A,x,y):
    X,Y,groups,coords=indices(x,y)
    H=A[np.ix_(X,Y)]
    gram=np.rint(16*(H.T@H)).astype(int)
    I=np.eye(len(Y),dtype=int).astype(object)*Q(1)
    def dot(i,ids,M):
        return sum((Q(int(gram[i,j]),16)*M[j] for j in ids if gram[i,j]),0*I[0])
    B=I.copy()
    a=I.copy()
    d=0*I
    h=Q(1,128)
    q=h/2
    earlier=[]
    for ids in groups[:2]:
        for i in ids:
            g=Q(int(gram[i,i]),16)
            d[i]=-q*(2*h*dot(i,range(len(Y)),I)-h*dot(i,earlier,d))/(1-q*q*g)
            a[i]=I[i]-d[i]/2
            B[i]=a[i]+q*(h*dot(i,earlier,a)+q*g*a[i])
        earlier.extend(ids)
    for i in groups[2]:
        B[i]=I[i]+h*h*(dot(i,earlier,a)+Q(int(gram[i,i]),16)*I[i])
    L=B.T
    assert np.max(np.abs(L.astype(float)-construct(H,groups)[0]))<1e-12
    return int(np.max(np.abs(coords[:,None]-coords[None,:])*(L!=0)))

root=Path(sys.argv[1])
for k,M in np.load(root/'repair-reference.npz').items():
    print('strip',k,correction(M,int(k),2))
for k,M in np.load(root/'new-ref.npz').items():
    if k.endswith('_A'):
        print('replication',k,correction(M,int(k[0]),int(k[1])))
