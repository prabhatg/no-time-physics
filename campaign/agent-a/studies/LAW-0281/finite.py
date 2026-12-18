"""Exploratory holdout on the nonlinear spin holonomy. Independent of the coefficient expansion."""
import numpy as np
from scipy.linalg import expm
from itertools import permutations
from lattice import i,j,k,l,r,tests,sgn,eps
P=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
g=np.stack([np.kron(a,b) for a,b in ((X,P),(Y,P),(Z,X),(Z,Y))])
gamma=np.einsum('aij,bjk->abik',g,g)
for a in range(4):gamma[a,a]=0
def labels(a,b):
    u,idx=np.unique(np.hstack([a,b]),axis=0,return_inverse=True)
    return u[:,:4],u[:,4:],idx.ravel()
a,b,idx=labels(np.vstack((i,j,k,i,i)),np.vstack((j,k,i,l,r)))
ix=idx.reshape(5,-1)
delta=b-a
def score(n,h,N):
    q=2*np.pi*n/N
    y=delta@h
    rot=y[:,:,None]*q[None,None,:]-q[None,:,None]*y[:,None,:]
    spin=np.einsum('nab,abij->nij',rot,gamma)/4
    s=np.sin((delta@q)/2)
    w=delta@q
    sinc=np.divide(s,w/2,out=np.ones_like(w),where=w!=0)
    def end(t):
        total=0
        for m in range(N):
            angle=2*np.pi*m/N
            u=-t*sinc*np.sin(angle+(a+b)@q/2)
            link=expm(spin*u[:,None,None])
            O=expm(rot*u[:,None,None])
            ei=delta+t*y*np.cos(angle+a@q)[:,None]
            ej=delta+t*y*np.cos(angle+b@q)[:,None]
            f=.5*(ei+np.einsum('nab,nb->na',O,ej))
            U,V,W=ix[:3]
            hol=link[U]@link[V]@link[W]
            F=-.5*np.einsum('abij,nji->nab',gamma,hol).real
            total+=sgn@np.einsum('abcd,nab,nc,nd->n',eps,F,f[ix[3]],f[ix[4]],optimize=True)
        return -total/(240*N*.5*t*t*(q@q)*(h*h).sum())
    coarse=end(.01)
    fine=end(.005)
    return coarse,fine,(4*fine-coarse)/3
for N in (4,8):
    ref=next(row.split()[2:] for row in open('lattice.log') if row.startswith(str(N)+' raw'))
    for num,(n,h) in enumerate(tests):
        res=score(n,h,N)
        print(N,num+1,*('%.9f'%(x if abs(x)>1e-10 else 0) for x in res))
        assert abs(res[2]-float(ref[num]))<1.e-7
