"""Time-dependent density versus loop velocity. Continuous-time free responses."""
import numpy as np
from math import factorial
from polar import solve
L=64
X=np.arange(L)*2*np.pi/L
x,y,z=np.meshgrid(X,X,X,indexing='ij',sparse=True)
u=[np.sin(i) for i in (x,y,z)]
q=[2-2*np.cos(i) for i in (x,y,z)]
D=sum(q)
k=np.arange(L)
times=np.r_[np.linspace(0,2,65),12.]
def sites(x0,W):
    a=np.arange(W)-W//2
    return np.stack(np.meshgrid([x0,x0+1],a,a,indexing='ij'),axis=-1).reshape(-1,3)
def sample(tensor,positions):
    return tensor[tuple(positions.T)]
def envelope(F,band,mass):
    # 8th-degree interpolation on panels of width .25
    from math import comb
    p=np.arange(9)/8
    B=np.array([comb(8,j)*p**j*(1-p)**(8-j) for j in range(9)]).T
    b=np.linalg.solve(B,np.stack([F[j:j+57:8] for j in range(9)]))
    return np.max(abs(b))+mass*(band*.25)**9/factorial(9)*factorial(8)/8**9
P=[sites(s,w) for s in (6,7) for w in (1,5)]
def inverse(x):return np.fft.ifftn(x)
for r in (1,0):
    _,I,K,*_=solve(.1,64,r)
    c=np.sqrt(K/I)
    E=np.sqrt(sum(i*i for i in u)+(.1+r*D/2)**2)
    d=[a/E for a in [*u,.1+r*D/2]]
    f=1 if r else .25
    meanmass=d[-1].mean()
    density=np.zeros((len(P),len(times)))
    osc=np.sqrt(D)*c
    drive=(q[0]+q[1])/I
    wave=density.copy()
    for j,t in enumerate(times):
        a=np.exp(-1j*t*E)
        Z=inverse(a)**2
        for i,h in enumerate(d):
            # kinetic components are odd in momentum
            Z+=(1 if i<3 else -1)*inverse(a*h)**2
        current=inverse(drive*np.cos(t*osc)).real
        for i,p in enumerate(P):
            density[i,j]=2*f*sample(Z,p).imag.mean()
            wave[i,j]=sample(current,p).mean()
    # covariance of densities and of circulation velocities
    C=np.zeros_like(E)
    C[0,0,0]=1
    for a in d:C-=abs(inverse(a))**2
    assert abs(C.sum())<1e-10 and abs(C[0,0,0]-(1-meanmass**2))<1e-12
    for tag,arr,cov,band,A in [('density',density,C*f,2*E.max(),2*f),('wave',wave,inverse(drive*osc/2).real,osc.max(),4/I)]:
        print(r,tag)
        for p,F in zip(P,arr):
            early=max(abs(F[:-1]))
            upper=envelope(F,band,A)
            var=sample(cov,(p[:,None]-p[None,:]).reshape(-1,3)).mean()
            assert var>0 and upper>=early-1e-13
            print(p[0,0],len(p),'early %.7g upper %.7g late %.7g RMS %.7g n %.5g pass'%(early,upper,F[-1],np.sqrt(var+.01),(var+.01)*1e14),upper<1e-7 and abs(F[-1])>=.001)
