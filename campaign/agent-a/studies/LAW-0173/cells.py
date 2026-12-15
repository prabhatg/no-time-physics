"""Finite cell control. Independent of the continuous cone derivative."""
import numpy as np
from scipy.special import exp1
from math import pi
s=1/(4*pi)
m2=1/16
p=np.arange(6)
q=4*np.sin(p*pi/6)**2
t=(q[:,None]+q).flatten()
def sphere(n):
    # 0 top, 1 bottom, belt 2..n+1
    faces=[]
    for k in range(n):
        a,b=k+2,(k+1)%n+2
        faces.extend([(0,a,b),(1,b,a)])
    edges={}
    for i,j,k in faces:
        for a,b in ((i,j),(j,k),(k,i)):
            edges.setdefault(tuple(sorted((a,b))),len(edges))
    B=np.zeros((n+2,len(edges)),dtype=int)
    C=np.zeros((len(edges),2*n),dtype=int)
    for (a,b),i in edges.items():
        B[a,i],B[b,i]=-1,1
    for l,(i,j,k) in enumerate(faces):
        for a,b in ((i,j),(j,k),(k,i)):
            C[edges[tuple(sorted((a,b)))],l]=1 if a<b else -1
    assert not np.any(B@C)
    e,U=np.linalg.eigh(B@B.T)
    f=np.linalg.eigvalsh(B.T@B+C@C.T)
    g=np.linalg.eigvalsh(C.T@C)
    def act(lam):
        return np.mean(exp1(s*(lam[:,None]+t+m2)),axis=1).sum()
    K=act(f)-act(e)-act(g)
    tip=(U[0,:]**2)@np.mean(np.exp(-s*(e[:,None]+t+m2))/(e[:,None]+t+m2),axis=1)
    return K,tip
I=np.mean(exp1(s*(t+m2)))
print('gauge per tip area', '%.10f'%(-I/2))
print('spokes replica relative signed E1/(2*(n−1)) tip dS/dxi at that geometry')
for b in (4,8,16):
    ref,_=sphere(b)
    for n in (1,2,3):
        k,h=sphere(n*b)
        assert abs(k+2*I)<1.e-9
        print(b,n,'-' if n==1 else '%.10f'%((k-n*ref)/(2*(n-1))),'%.10f'%(-2*pi*h))
