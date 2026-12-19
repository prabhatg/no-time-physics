import numpy as np
from scipy.integrate import quad
from scipy.stats import sem
from math import pi
def f(x):return 16*x*x*(1-x)**2
rng=np.random.default_rng(32902)
records=[]
for eps in [0,.002]:
    def g(x):return 1+eps*f(x)
    def integral(F):return quad(F,0,1,epsabs=1e-13)[0]
    L=integral(g);T=g(.5)
    volume=integral(lambda x:g(x)**4*(1+x)**2)/(7/3)
    photon=integral(lambda x:g(x)/g(x))
    massive=integral(lambda x:1/np.sqrt(1-(g(x)/2)**2))
    print('eps photon massive clock length volume',eps,photon,massive,T,L,volume)
    for n in [64,256]:
        x=(np.arange(n)+.5)/n
        for rate in [4000,16000,64000]:
            rows=[]
            for j in range(512):
                # Shared-successor multiplicities on a shuffled marked radial path.
                # Zero hits are retained as marked gaps. Erasure cost recorded.
                u=rng.permutation(n)
                rod=rng.poisson(rate*g(x[u])/n)
                tick=rng.poisson(rate*T)
                vol=rng.poisson(rate*volume)
                rows.append([rod.sum()/rate,tick/rate,vol/rate,(rod==0).any()])
            A=np.array(rows);m=A.mean(0);e=sem(A)
            assert np.all(abs(m[:3]-[L,T,volume])<5*e[:3]+.0002)
            print(n,rate,'rod bias, SE, clock, volume, incomplete',m[0]-L,e[0],*m[1:])
            records.append([eps,n,rate,*m,*e])
    # Scaling g by two, independent 1D and 4D rate compensation.
    assert np.allclose(g(x)*4000,2*g(x)*2000)
    assert np.allclose(g(x)**4*4000,(2*g(x))**4*250)
    # Identical events and causal adjacency under a positive conformal factor.
    time=rng.random(200)
    pts=rng.normal(size=(200,3))
    z=time[:,None]-time
    q=(np.linalg.norm(pts[:,None]-pts,axis=2)**2-z*z)
    assert np.array_equal((z>0)&(q<=0),(z>0)&(g(time)[:,None]**2*q<=0))
np.savetxt('order.dat',records,fmt='%.13g')
# A finite spectral cutoff need not preserve pointwise microcausality.
for n in (8,16,32,64,128,256):
    k=np.arange(1,n+1)*pi
    def comm(t):return np.sum(2*np.sin(k*.2)*np.sin(k*.71)*np.sin(k*t)/k)
    print(n,'rescaled commutator spacelike timelike',comm(.14),comm(.65))
# Control of massless electromagnetic geometric optics in four dimensions.
for x in [0.,.37,.5,1.]:
    A=g(x);H=np.diag([-1.,1.,1.,1.])*A**2
    F=np.array([[0,1.,0,0],[-1,0,1.,0],[0,-1,0,0],[0,0,0,0]])
    form=np.sqrt(-np.linalg.det(H))*np.linalg.inv(H)@F@np.linalg.inv(H)
    S=np.diag([-1.,1.,1.,1.])
    assert np.max(abs(form-S@F@S))<1e-12
print('4D Maxwell conformal constitutive check passed')
