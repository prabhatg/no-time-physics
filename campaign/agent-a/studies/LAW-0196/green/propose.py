"""Untrusted binary64 proposals. Direct axial Fourier sum, SciPy quadrature."""
import numpy as np
from scipy.special import ellipkm1
from scipy.integrate import quad
from math import pi,sin,cos,isqrt
a=pi/4
c=1/(8*a)
def abulk(t):
    u=4*sin(t/2)**2
    if t==0: return 0
    return 2/pi**2*ellipkm1(u*(u+8)/(u+4)**2)/(u+4)
inf=np.array([quad(abulk,0,pi,weight="cos",wvar=float(r),epsabs=1e-13,limit=500)[0] for r in range(385)])
def lap(m):return 4*np.sin(pi*np.arange(m//2+1)/m)**2
with open('boxes.txt','w') as fo,open('shifts.txt','w') as fs:
 for L in [384,512,768]:
    for M in [8,16,32,64,128,L]:
        u=lap(M)
        w=2*np.ones_like(u)
        w[0]=w[-1]=1
        s=(u[:,None]+u).ravel()
        z=np.outer(w,w).ravel()/M**2
        az=np.array([sum(z[1:]/s[1:]) if j==0 else np.sum(z/(s+j)) for j in lap(L)])
        G=np.fft.irfft(az)
        D=np.sqrt(s[1:]*(s[1:]+4))
        q=2/(s[1:]+2+D)
        v=35/(2*M**2)+np.sum((1-q**35)/D*z[1:])
        rr=1+isqrt(L//2)
        values=[c*G[0],c*(G[0]-G[1]),c*(G[0]-G[35]),c*v]+[c*(G[r]-G[r+1])/a for r in (rr,35)]
        print(L,M,*[round(t*1e12) for t in values],file=fo)
        if L==M:
            for r in range(L//2+1):
                print(L,r,round(1e9*c*(inf[r]-G[r])),file=fs)
