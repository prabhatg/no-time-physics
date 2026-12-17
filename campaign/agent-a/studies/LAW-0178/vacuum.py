"""Whole Brillouin zone, no infinite-volume substitution. Real periodic grid."""
import numpy as np
from math import pi
def check(L):
    D=4*np.sin(np.arange(L)*pi/L)**2
    d=D[:,None]+D[None,:]
    r=[(0,0),(8,0),(16,0),(10,0),(20,0),(6,8),(12,16)]
    greens=np.zeros((L,L)); dens=np.zeros(6); cov=0
    for i in range(L):
        k=d+D[i]
        if i==0:k[0,0]=np.inf
        greens+=1/k
        if i==0:k[0,0]=1.
        s2=k/16
        Omega=np.sqrt(s2*(1-s2))
        # oriented plaquette squared boundary in k space = d
        cov+=np.sum(d/(2*Omega))
        for j,w in enumerate((2*np.arcsin(np.sqrt(s2)),2*Omega)):
            if i==0:w[0,0]=0
            dens[3*j]+=w.sum()
            if i==0:w[0,0]=np.inf
            for u,T in enumerate((.04,.2)):
                b=2*w[1:,:]/np.expm1(w[1:,:]/T)
                z=w[0,1:] if i==0 else w[0,:]
                dens[3*j+1+u]+=b.sum()+(2*z/np.expm1(z/T)).sum()
    cov/=L**3
    dens/=L**3
    G=np.fft.ifft2(greens).real/L
    assert abs(6*(G[0,0]-G[1,0])-(1-1/L**3))<1e-12
    print('L',L,'G00 %.11f'%G[0,0],'var %.11f'%cov,'V1 %.11f V2 %.11f'%(np.exp(-cov/2),np.exp(-2*cov)))
    for j in (0,1):
        print(['log','invariant'][j],'vacuum %.10f thermal %.11g %.11g'%tuple(dens[3*j:3*j+3]))
        for u,T in enumerate((.04,.2)):
            x=dens[3*j+1+u]/(pi*pi*T**4/(15*.5**3))
            print('T',T,'relative to continuum %.8f'%x)
            if T==.04 and L==256: assert abs(x-1)<.05
    if L>=128:
        for j,b in [(1,8),(3,10),(5,10)]:
            a=G[r[j]]-G[r[j+1]]
            ratio=a*8*pi*b
            print('potential',r[j],r[j+1],'difference %.11f ratio %.9f'%(a,ratio))
            assert abs(ratio-1)<.05
    return np.exp(-cov/2)
g=[check(L) for L in (32,64,128,256)]
assert abs(g[-1]-g[-2])<.001
