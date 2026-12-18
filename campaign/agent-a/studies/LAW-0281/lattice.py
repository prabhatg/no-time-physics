"""Bloch Hessian on the complete translation cell. Coherent branch only."""
import numpy as np
from itertools import permutations
from math import pi
E=np.eye(4)
x,y,z,w=E
P=lambda a:np.outer(a,a)
S=lambda a,b:np.outer(a,b)+np.outer(b,a)
v=x-y
tests=[(w,S(x,y)),(w,P(x)-P(y)),(x+y,S(v,z)),(x+y,P(v)-2*P(z)),
       (w,P(w)),(w,S(x,w)),(w,P(x)),(w,P(x)+P(w)),(x+y,P(x)+S(x,y))]
def sign(t):return (-1)**sum(a>b for j,a in enumerate(t) for b in t[j+1:])
eps=np.zeros((4,)*4)
for t in permutations(range(4)):eps[t]=sign(t)
allrows=[]
for axes in permutations(range(4)):
    simplex=np.vstack([np.zeros(4),E[list(axes)].cumsum(axis=0)])
    for order in permutations(range(5)):
        allrows.append((sign(axes)*sign(order),simplex[list(order)]))
sgn=np.array([r[0] for r in allrows])
i,j,k,l,r=np.array([row for _,row in allrows]).transpose(1,0,2)
edges=np.stack([j-i,k-j,i-k,l-i,r-i])
mids=np.stack([j+i,k+j,i+k,l+i,r+i])/2-i
didx=np.unique(edges.reshape(-1,4),axis=0,return_inverse=True)
dirs,index=didx[0],didx[1].reshape(5,-1)
def wedge(a,b):return np.einsum('ijkm,rk,rm->rij',eps,a,b)
W=wedge(l-i,r-i)
def K(n,h,N):
    t=2*pi/N
    q=t*n
    # integrate first-order spin transport along each edge, same direction at every point
    a=dirs@h.T
    rot=(a[:,:,None]*q[None,None,:]-q[None,:,None]*a[:,None,:])
    om=1j*rot*np.sinc(dirs@q/(2*pi))[:,None,None]
    links=om[index]*np.exp(1j*(mids@q))[:,:,None,None]
    A,B,C,L,R=links
    linear=A+B+C
    def comm(a,b):return ((a@b.conj())-(b@a.conj())).real
    second=.5*(comm(A,B)+comm(A,C)+comm(B,C))
    def f(d,gen):return .5*((d@h.T)*(1+np.exp(1j*(d@q)))[:,None]+np.einsum('nij,nj->ni',gen,d))
    # averaged second-order term divided by mean wave profile squared
    D=wedge(f(l-i,L),r-i)+wedge(l-i,f(r-i,R))
    val=(sgn@((second*W+(linear*D.conj()).real).sum(axis=(1,2))))
    return -val/(240*(q@q)*(h*h).sum())
def out(a):
    return ' '.join('%.10f'%(v if abs(v)>5e-12 else 0) for v in a)
if __name__=='__main__':
    previous=None
    for N in (4,8,16,32,64,128,256):
        vals=np.array([K(n,h,N) for n,h in tests])
        print(N,'raw',out(vals))
        print(N,'opposite diagonal',out([K(n*np.array([1,-1,1,1]),h*np.outer([1,-1,1,1],[1,-1,1,1]),N) for n,h in [tests[j] for j in (2,3,8)]]))
        if previous is not None:
            new=(4*vals-previous)/3
            print(N,'extrap',out(new))
        previous=vals
