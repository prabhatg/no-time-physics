from pathlib import Path
import numpy as np,sys,subprocess,tempfile,math
def initial(n,L,seed,cut,kind):
    rng=np.random.default_rng(seed)
    quads=np.zeros((4,n,n,n),complex)
    a=(1+np.sqrt(.5))**.25
    if kind.startswith('fall'):a=float(kind[4:])/100.
    C=np.array([a*a*(7*a**4-3)/4,a*a*(a**4-1)/4])
    eps=9059.320649/(2.435e18*.938272)**.5
    z=math.ceil(cut*L/(2*math.pi))
    for i in range(z+1):
        for j in range(-z,z+1):
            for k in range(-z,z+1):
                if (i,j,k)<=(0,0,0):continue
                p=np.array([i,j,k]); q=2*np.pi*p/L
                if q@q>cut**2 or min(C+q@q)<=0:continue
                om=np.sqrt(C+q@q)
                # Symmetrized oscillator covariance. Complex coefficients, opposite waves conjugate.
                g=rng.standard_normal((2,4));v=(g[0]+1j*g[1])*eps*np.sqrt(np.r_[1/om,om]/(4*L**3))
                quads[:,i,j,k]=v;quads[:,-i,-j,-k]=v.conjugate()
    u=np.fft.ifftn(quads,axes=(1,2,3),norm='forward').real.copy()
    if kind=='rad':u[1::2]=0.
    if kind=='null':u[:]=0.
    u[0]+=a
    if kind.startswith('fall'):u[2]+=.25*a*a*np.sqrt(2-a**4)
    u[3]-=np.mean(u[0]*u[3]-u[1]*u[2])/np.mean(u[0])
    return u
