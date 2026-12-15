"""Ward audit. All shifts are mean values above the Gaussian ground."""
from itertools import product
from fractions import Fraction as F
from math import pi, sqrt
import numpy as np
from scipy import sparse

def geometry(L):
    V=L**3
    u=np.arange(V)
    inc=np.array([np.roll(u.reshape((L,)*3),-1,i).ravel() for i in range(3)])
    def perm(rows,cols,shape):
        return sparse.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=shape)
    d=perm(np.arange(3*V),inc.ravel(),(3*V,V))-perm(np.arange(3*V),np.tile(u,3),(3*V,V))
    verts=[]; edges=[]
    for i in range(3):
        j=(i+1)%3
        verts.append(np.stack([u,inc[i],inc[i,inc[j]],inc[j]],axis=-1))
        edges.append(np.stack([i*V+u,j*V+inc[i],i*V+inc[j],j*V+u],axis=-1))
    B0=np.roll(np.eye(4),-1,axis=0)-np.eye(4)
    lift=lambda a:sparse.kron(sparse.eye(3*V),a,format='csr')
    B=lift(B0)
    C=lift(np.eye(4)-.25)@perm(np.arange(12*V),np.ravel(verts),(12*V,V))
    R=lift(np.diag([1,1,-1,-1]))@perm(np.arange(12*V),np.ravel(edges),(12*V,3*V))
    assert (B@C-R@d).nnz==0 and (R.T@R-4*sparse.eye(3*V)).nnz==0
    return d,B,C,R,lift(np.array([[5,-1,-3,-1],[-1,5,-1,-3],[-3,-1,5,-1],[-1,-3,-1,5]])/16)

def symbol(L):
    x=4*np.sin(np.arange(L)*pi/L)**2
    a,b,c=x[:,None,None],x[None,:,None],x[None,None,:]
    return a+b+c-3*(a*b+a*c+b*c)/16

L=5
V=L**3
d,B,C,R,pinv=geometry(L)
Lf=B.T@B
assert (Lf@pinv@C-C).nnz==0
S=C.T@pinv@C
err=np.max(abs(np.fft.fftn(S.toarray()[:,0].reshape((L,)*3))-symbol(L)))
assert err<1e-10
print('symbol matches, errors below 1e-10',bool(err<1e-10))
Sinv=np.linalg.pinv(S.toarray(),hermitian=True)
for r in [(0,0,0),(1,0,0),(1,1,0),(1,2,2)]:
    rho=np.zeros((L,)*3);rho[r]+=1;rho[0,0,0]-=1
    rho=rho.ravel()
    n=pinv@C@(Sinv@rho)
    assert np.max(abs(C.T@n-rho))<1e-10
    shot=abs(np.fft.fftn(rho.reshape((L,)*3)))**2
    s=symbol(L);s[0,0,0]=1
    W=n@(Lf@n)
    assert abs(W-np.mean(shot/s))<1e-10
    print('pair',r,'energy %.9f'%W)

def scalar(m): return F(round(m*65536),65536)
def launch(L):
    d,B,C,R,_=geometry(L)
    V=L**3
    Lv=d.T@d;Lf=B.T@B
    K=Lf@C@(C.T@C)-4*C@Lv
    assert (C.T@K).nnz==0
    assert (C.T@B.T@R-4*d.T).nnz==0
    probes=[('x',F(3,2)),('xx',3),('xy',F(5,2)),('xxx',F(9,2)),('xyXY',F(9,2)),('xX',0)]
    first=None
    for path,ideal in probes:
        j=np.zeros((3,L,L,L))
        p=np.zeros(3,int)
        acc=np.zeros(12*V)
        for ch in path:
            i='xyz'.index(ch.lower()); sign=1 if ch.islower() else -1
            if sign==-1:p[i]-=1
            edge=np.zeros_like(j)
            edge[(i,*p)]=sign
            j+=edge
            if sign==1:p[i]+=1
            delta=B.T@R@edge.ravel()/4
            acc+=delta
            assert np.array_equal(C.T@acc,d.T@j.ravel())
        shift=B.T@R@j.ravel()/4
        assert np.array_equal(acc,shift)
        rho=d.T@j.ravel()
        h=K@rho
        a=scalar(h@(Lf@h)); b=scalar(2*h@(Lf@shift)); w=scalar(shift@(Lf@shift))
        assert w==ideal
        if first is None:
            first=-b/a
            print('side',L,'dressing coefficient',first)
        held=w+b*first+a*first**2
        print('path',path,'work',w,'rival',held,'gap %.9f'%float(held-w))
        if path in ('x','xyXY','xX'): assert w==held
        if path=='xx': assert abs(w-held)>.001
        if path=='x':
            for N,e in product([1,2,4,16,64],[1,2]):
                print('N',N,'charge',e,'work',w*e**2/N,'minimum mean occupation',F(1,4)+scalar(shift.min())*e/N)
for L in (8,12):launch(L)

for L in [16,32,64,128,256]:
    # sum the x and y Fourier factors at z=0, then transform.
    x=4*np.sin(np.arange(L)*pi/L)**2
    a,b=x[:,None],x[None,:]
    for mu2 in (0,.25):
        g=np.zeros_like(a+b)
        for i,c in enumerate(x):
            s=a+b+c-3*(a*b+a*c+b*c)/16+mu2
            if i==0 and mu2==0:s[0,0]=np.inf
            g+=1/s/L
        g=np.fft.ifft2(g).real
        for i,j in [(4,0),(5,0),(3,4)]:
            length=sqrt(i*i+j*j)
            val=2*(g[i,j]-g[2*i,2*j])
            ratio=val*4*pi*length
            print('L',L,'mu2',mu2,'xy',i,j,'difference %.10f ratio %.8f'%(val,ratio))
            if L==256 and mu2==0:assert abs(ratio-1)<.05
            if L==256 and mu2>0:assert ratio<.5
