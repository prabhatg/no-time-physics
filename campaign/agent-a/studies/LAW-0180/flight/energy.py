import numpy as np
from scipy.fft import rfftn,irfftn
for L in (32,64):
    for w in (1,0):
        q=2*np.pi*np.arange(L)/L
        h=np.stack(np.meshgrid(q,q,q,indexing='ij'))
        d=np.concatenate([np.sin(h),(.1+w*(1-np.cos(h)).sum(axis=0))[None]])
        e=np.linalg.norm(d,axis=0)
        d/=e
        for n in (32,48):
            x,y=np.polynomial.legendre.leggauss(n)
            kernel=0
            for t,a in zip((1+x)/(1-x),2*y/(1-x)**2):
                z=np.exp(-t*e)
                k=abs(rfftn(z))**2
                for j in d:k-=abs(rfftn(j*z))**2
                kernel+=a*k
            u=irfftn(kernel)/L**3
            u[0,0,0]=1
            assert u.min()>0
            errs=[]
            for p in [(1,0,0),(1,2,3),(L//2,0,0)]:
                exact=((1-(d*np.roll(d,p,axis=(1,2,3))).sum(axis=0))/(e+np.roll(e,p,axis=(0,1,2)))).mean()
                errs.append(abs(u[p]/exact-1))
            z=1/u;z[0,0,0]=0
            G=np.fft.ifftn(z).real
            D=lambda v:G[v]-G[16,0,0]
            span=lambda v:16/(1+D(v)/D((8,0,0)))
            r=span((4,4,2))
            assert abs(r-span((4,-4,2)))<1e-9
            print('L',L,'Wilson',w,'n',n,'error %.3g span %.8f axis %.8f'%(max(errs),r,span((6,0,0))))
