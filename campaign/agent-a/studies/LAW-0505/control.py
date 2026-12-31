"""Heavy induced Wilson test, finite-N local fluctuation bound and speed controls."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from math import pi,sqrt,asinh,sin,log
from itertools import combinations
from response import kernel,m0

def torus(links):
    L=links.shape[0]
    i=np.arange(L**4)
    p=np.array(np.unravel_index(i,(L,)*4))
    t=np.zeros((len(i),len(i)),complex)
    for j in range(4):
        k=np.roll(i.reshape((L,)*4),-1,j).ravel()
        t[i,k]=.5*(-1.)**(p[:j].sum(0)+(p[j]==L-1))*links[...,j].ravel()
    H=t-t.conj().T
    # bipartite singular values
    b=p.sum(0)%2
    D=H[b==0][:,b==1]
    return np.linalg.eigvalsh(D@D.conj().T)
rng=np.random.default_rng(505)
U=np.exp(2j*pi*rng.random((6,6,6,6,4)))
x,y=torus(np.ones_like(U)),torus(U)
P=0
for i,j in combinations(range(4),2):
    a,b=U[...,i],U[...,j]
    P+=np.sum(1-(a*np.roll(b,-1,i)*np.conj(b*np.roll(a,-1,j))).real)
print('V',6**4,'plaquette deficit %.9f'%P)
assert abs(x.sum()-y.sum())<1e-9 and abs(4*(y@y-x@x)-P)<1e-8
prev=1.
for m in [10.,20.,40.]:
    ls=np.log1p(x/m**2).sum()-np.log1p(y/m**2).sum()
    ratio=8*m**4*ls/P
    print('gap %g logdet loss %.9g rescaled ratio %.9g'%(m,ls,ratio))
    assert abs(ratio-1)<prev
    prev=abs(ratio-1)
assert prev<.02
print("Wilson transition scale N/m^4 using beta about 1.011",8*1.011)
t=np.arange(128)*2*pi/128
for N in (0,1,2,3,8,16,32):
    # One-link conditional density proportional to (1+b cos(theta))^N
    def r(b):
        w=(1+b*np.cos(t))**N
        return w@np.cos(t)/w.sum()
    assert abs(r(1)-N/(N+1))<1e-12
    print('N %d harmonic bound %.8f mean plaquette deficit floor %.8f'%(N,r(1) if N else 0,1/(1+N)))
k,l=kernel(m0,32)
c=-l/k
print('controlled soft LEP speed margin %.9g'%((.000510999/104.5)**2/2))
print('matter Planck radial group correction at LEP %.9g'%((104.5/1.22089e19)**2))
print('conditional extrapolation EQG2 GeV %.8g ratio to limit %.7g'%(1.22089e19/sqrt(2*c),1.22089e19/sqrt(2*c)/6.9e11))
print('polarization-only LR 1 size .025 power .025')
for p in [.1,.05,.025]:
    e=asinh(sin(p))
    w=2*asinh(sin(p/2))
    print('massless axis k %.3g normalized curvature matter %.8g plaquette %.8g'%(p,(1-e/p)/p**2,(1-w/p)/p**2))
# small residual photon-only anisotropy at fixed static electric response
for eps in [0,1e-10,1e-6]:
    dv=eps/(1+sqrt(1-eps))
    print('magnetic reduction %.3g speed deficit %.7g crosses LEP %s'%(eps,dv,dv>1.2e-11))
