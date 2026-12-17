"""Gauge test for a Coulomb-dressed pair. This control uses a tree-lift Poisson map."""
import numpy as np
def grad(a):
    return np.array([a-np.roll(a,-1,axis=i) for i in range(3)])
def div(A):
    return sum(u-np.roll(u,1,axis=i) for i,u in enumerate(A))
def inverse(b):
    n=b.shape[0]
    d=4*np.sum(np.sin(np.pi*np.indices(b.shape)/n)**2,axis=0)
    assert np.sum(d<1e-12)==1
    d[0,0,0]=np.inf
    out=np.fft.ifftn(np.fft.fftn(b)/d).real
    assert np.max(abs(div(grad(out))-b+b.mean()))<1e-10
    return out
def bare(A):
    return np.exp(-1j*inverse(div(A)))
def rooted(U,order):
    # Paths take all positive steps of one coordinate before moving on.
    T=np.ones(U.shape[1:],complex)
    n=T.shape[0]
    for x in np.ndindex(T.shape):
        y=[0,0,0]
        for d in order:
            for _ in range(x[d]):
                T[x]*=U[(d,*y)]
                y[d]+=1
    Z=np.array([T*u*np.roll(T,-1,axis=i).conj() for i,u in enumerate(U)])
    return T*bare(np.angle(Z))
def relative(z):
    return z*z.flat[0].conj()
rng=np.random.default_rng(187)
for L in [4,6,8]:
    box=(L,)*3
    a=rng.uniform(-np.pi,np.pi,size=box)
    g=np.exp(1j*a)
    b=np.zeros(box);b.flat[0]=1
    j=grad(inverse(b))
    assert np.allclose(div(j),b-1/L**3)
    assert np.isclose(div(j).sum(),0)
    raw=bare(grad(a))*g
    assert np.max(abs(raw-np.exp(1j*a.mean())))<1e-12
    naive=bare(np.angle(np.exp(1j*grad(a))))*g
    leak=np.max(abs(relative(naive)-1))
    assert leak>1
    print('L',L,'zero-mode',1/L**3,'pure-gauge spurious max',round(leak,7))
    for sz in [.001,1.]:
        A=sz*rng.uniform(-np.pi,np.pi,size=(3,*box))
        U,V=np.exp(1j*A),np.exp(1j*(A+grad(a)))
        F=rooted(U,[0,1,2])
        G=rooted(V,[0,1,2])*g
        assert np.max(abs(G-g.flat[0]*F))<1e-11
        diff=np.max(abs(relative(F)-relative(rooted(U,[2,1,0]))))
        if sz<1:
            assert np.max(abs(relative(F)-relative(bare(A))))<1e-11
            assert diff<1e-11
        else:assert diff>.1
        print('amplitude',sz,'gauge residual <1e-11','tree variation',round(diff,7))
    # Temporal phase fixing leaves a temporal holonomy and is undefined at zero sum.
    a0,a1=rng.uniform(-np.pi,np.pi,2)
    H=np.exp(1j*rng.uniform(-np.pi,np.pi,box))
    avg=lambda z:z.sum()/abs(z.sum())
    assert abs(avg(H*np.exp(1j*(a0-a1)))-avg(H)*np.exp(1j*(a0-a1)))<1e-12
    # Compact Coulomb stationarity alone does not select a unique branch.
    # U=1 gauge copies exp(i 2*pi*x/L), transformed spatial phase -2*pi/L.
    if L>4:
        assert np.cos(2*np.pi/L)>0
        print('pure winding local maxima alternative link functional',round((2+np.cos(2*np.pi/L))/3,8))
