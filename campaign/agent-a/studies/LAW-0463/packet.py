"""A compact TT pulse, a second-order constraint solve, and cuts through its support."""
import numpy as np
def out(*a):print(*(f'{x:.9g}' if isinstance(x,(float,np.floating)) else x for x in a))
N=25
X=np.moveaxis(np.indices((N,)*3),0,-1)-N//2
def D(x,j):return (np.roll(x,-1,j)-np.roll(x,1,j))/2
def div(x):return sum(D(x[...,j],j) for j in range(3))
def grad(x):return np.stack([D(x,j) for j in range(3)],-1)
def tr(t):return np.trace(t,axis1=-2,axis2=-1)
def dot(x,y):return np.sum(x*y,axis=-1)
def norm(x):return dot(x,x)
def trans(t):return t.swapaxes(-1,-2)
eye=np.eye(3)
def curl(t):
    a=np.stack([D(t[...,(j+2)%3,:],(j+1)%3)-D(t[...,(j+1)%3,:],(j+2)%3) for j in range(3)],-2)
    return (a+trans(a))/2
def cross(u,v):return np.sum(np.cross(u,v,axisa=-2,axisb=-2,axisc=-2),-1)
def small(x):assert np.max(abs(x))<1.e-10,np.max(abs(x))
# A polynomial TT initial metric. Apply k^4 Lambda to a point tensor.
def op(x):return -sum(D(D(x,j),j) for j in range(3))+grad(div(x))
f=np.all(X==[0,0,0],-1).astype(float)
A=f[...,None,None]*np.diag([1,-1,0])
h=trans(op(trans(op(A))))-op(tr(op(A))[...,None,None]*eye)/2
U=D(h,2)/2
V=curl(h)/2
E=curl(V)
B=-curl(U)
for field in (h,U,V,E,B):
    small(div(field));small(tr(field));small(field-trans(field))
    small(field[np.max(abs(X),axis=-1)>6])
rho=(tr(U@U)+tr(V@V))/4
j=cross(U,V)/2
sigma=rho[...,None,None]*eye-(U@U+V@V)/2
S=sigma-tr(sigma)[...,None,None]*eye/3
small(tr(sigma)-rho)
out("naive product residual",np.max(abs((tr(U@E)+tr(V@B))/2+div(j))))
out("naive product residual",np.max(abs((cross(E,V)+cross(U,B))/2+div(sigma))))
def link_div(A,C):
    flux=force=0.
    for i in range(3):
        D1,D2=np.roll(A,-1,i),np.roll(C,-1,i)
        ef=(cross(A,D2)+cross(D1,C))[...,i]/4
        sf=((tr(A@D1)+tr(C@D2))[...,None,None]*eye-
            A@D1-D1@A-C@D2-D2@C)[...,i]/4
        flux+=ef-np.roll(ef,1,i)
        force+=sf-np.roll(sf,1,i)
    return flux,force
ef,sf=link_div(U,V)
small((tr(U@E)+tr(V@B))/2+ef)
small((cross(E,V)+cross(U,B))/2+sf)
out('polarized link continuity both residuals below 1e-10')
H=rho.sum()
P=j.sum(axis=(0,1,2))
small(P[2]-np.sum(D(h,2)**2)/8)
assert 0<P[2]<H
out('physical energy and Pz',H,P[2])
# Symbol i sin k. Minimum-norm STF solution at each nonzero mode.
k=np.sin(2*np.pi*np.fft.fftfreq(N))
K=np.stack(np.meshgrid(k,k,k,indexing='ij'),-1)
r=norm(K)
r[0,0,0]=1
def lift(v):
    z=-1j*np.fft.fftn(v,axes=(0,1,2))
    a=dot(K,z)
    L=(K[...,None]*z[...,None,:]+z[...,None]*K[...,None,:]-
       .5*a[...,None,None]*(eye+K[...,None]*K[...,None,:]/r[...,None,None]))/r[...,None,None]
    u=np.fft.ifftn(L,axes=(0,1,2))
    small(u.imag);small(div(u.real)-v);small(tr(u.real))
    return u.real
skew=np.stack([np.cross(eye[i],j) for i in range(3)],axis=-1)
# column i = e_i cross j
E2=lift(2*grad(rho)/3-div(S))
B2=lift(-div(skew))
FE=E2+S-2*rho[...,None,None]*eye/3
FB=B2+skew
small(div(FE));small(div(FB))
def charge(F,w,mask):
    ans=0.
    for i in range(3):
        y=F[...,i]
        cut=mask.astype(int)-np.roll(mask.astype(int),-1,i)
        ans+=np.sum(cut*(dot(w,np.roll(y,-1,i))+dot(np.roll(w,-1,i),y)))/2
    return -ans/2
rot=np.cross([0,0,1],X)
box=np.max(abs(X),-1)<=8
assert charge(E,X,box)==charge(B,rot,box)==0
for i,mask in enumerate([box,box&(X[...,2]<0),box&(X[...,2]>=0),box&(X[...,0]+X[...,1]<2)]):
    M=charge(FE,X,mask)
    p=charge(FB,rot,mask)
    small(M-rho[mask].sum());small(p-j[...,2][mask].sum())
    out('cut, recovered E, Pz, raw E2, raw B2',i,M,p,charge(E2,X,mask),charge(B2,rot,mask))
out('linear compact shell 0 0. corrected shared faces agree with volume within 1e-10')
