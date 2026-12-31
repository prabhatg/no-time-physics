"""Finite checks of the compact-link inverse decay argument. No Monte Carlo phase claim."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from math import pi,sqrt,log1p,exp,ceil
from itertools import product,combinations
from charge import clifford,cut,me
rng=np.random.default_rng(506)
p=17/30000
q=16*p**(3/8)
theta=1e-4
t=theta**2/2000
c=theta**2/64
rho=theta**2/10000
C=16*sqrt(3)*(17/2)**2*(1+sqrt(1/(1-.98)))
print('p %.9g q %.9g q8 %.9g prefactor %.9g'%(p,q,q**8,C))
print('c %.9g perturbation %.9g rate %.9g'%(c,8*t,rho))
assert q<.98 and C<20000 and 8*t<c/2 and log1p(t)/4>=rho
print('scale GeV %.9g ratio %.9g cutoff_max_GeV %.9g'%(rho*cut,rho*cut/me,me/rho))
print('general bound minimum degree',ceil((sqrt(1e-10*cut/me)-1)/2))
V=4**4
grid=np.arange(V).reshape((4,)*4)
coord=np.array(np.unravel_index(np.arange(V),grid.shape)).T
nbr=np.array([np.roll(grid,-1,i).ravel() for i in range(4)])
def face(x,i,j):
    return [(x,i),(nbr[i,x],j),(nbr[j,x],i),(x,j)]
planes=list(combinations(range(4),2))
for x in range(V):
    f=[face(x,i,j) for i,j in planes]
    assert all(sum(u[1] in v for v in f)==1 for u in f)
for parity in range(2):
    edges=[e for x in range(V) if sum(coord[x])%2==parity for ij in [(0,1),(2,3)] for e in face(x,*ij)]
    assert len(set(edges))==len(edges)
print('256 six-face private edge tests and both 1024-edge disjoint sets passed')
G=clifford()
def build(U,d,T,m):
    n=len(U)
    h=4*len(T[0])
    H=np.zeros((n,h,n,h),complex)
    sites=np.arange(n)
    for j in range(4):
        v=np.roll(sites.reshape((d,)*4),-1,j).ravel()
        A=U[:,j,None,None]*np.kron(T[j],(np.eye(4)-G[j])/2)
        B=U[:,j,None,None].conj()*np.kron(T[j],(np.eye(4)+G[j])/2)
        H[sites,:,v,:]-=A
        H[v,:,sites,:]-=B
    return H.reshape(n*h,n*h)+(4+m)*np.eye(n*h)
# Compute actual one-link Fourier support of determinants on a 2^4 torus.
U=np.exp(2j*pi*rng.random((16,4)))
P=np.ones((4,4))/4
v=(np.eye(4)-P)*2/sqrt(3)
for T,d in [([(np.ones((4,4))-np.eye(4))/3]*4,8),([P+np.outer(a,a) for a in v],4)]:
    zz=[]
    for j in range(41):
        U[0,0]=np.exp(2j*pi*j/41)
        sign,val=np.linalg.slogdet(build(U,2,T,.01))
        assert abs(sign-1)<1e-10
        zz.append(val)
    w=np.exp(zz-np.mean(zz))
    z=np.fft.fft(w/w.mean())/41
    assert max(abs(z[d+1:-d]))<1e-11 and w.max()/w.mean()<2*d+1
    print('D',d,'peak/mean %.8g out-of-band below 1e-11'%(w.max()/w.mean()))
# Amplify the proof parameters so coercivity and conjugation are observable numerically.
from scipy.sparse.csgraph import dijkstra
from scipy.sparse import coo_matrix
for scale in [.12,.3,.7]:
    U=np.exp(1j*scale*rng.normal(size=(V,4)))
    u=np.array([U[:,i]*U[nbr[i],j]*(U[nbr[j],i]*U[:,j]).conj() for i,j in planes])
    th=.55
    good=np.max(abs(np.angle(u[[0,5]])),axis=0)>=th
    edges=(good[nbr]&good).astype(float)
    row=np.tile(np.arange(V),4)
    W=coo_matrix((edges.ravel(),(row,nbr.ravel())),shape=(V,V)).tocsr()
    dist=dijkstra(W,directed=False,indices=0)
    assert np.max(abs(dist[nbr]-dist))<=1
    H=build(U,4,[np.ones((1,1))]*4,.0)
    E=(H+H.conj().T)/2
    a=th**2/64
    g=np.repeat(good,4)
    assert np.linalg.eigvalsh(E-np.diag(a*g))[0]>-1e-10
    tau=th**2/2000
    diag=(1+tau)**np.repeat(dist,4)
    L=H*(diag[:,None]/diag[None,:])
    R=(L+L.conj().T)/2-E/2
    assert np.linalg.eigvalsh(R)[0]>-1e-10
    assert np.max(np.abs((L-H)[~g,:]))<1e-11
    print('stress %.2f good %d max cost %d retained energy passed'%(scale,good.sum(),dist.max()))
