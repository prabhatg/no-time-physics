"""Finite inverse response via reciprocal singular values. No eigenvalue inversion."""
import numpy as np
rng=np.random.default_rng(309654)
def hop(u,v):
    # returns right branch, points in ascending v
    n=len(u);a=np.zeros((n,n))
    for i in range(n-1):
        t=u[i+1:]-u[i]
        w=np.minimum.accumulate(np.where(t>0,t,np.inf))
        a[i+1:,i]=np.where(t==w,t,0.)/2
    return a
for rho in (128,256,512):
    ell=rho**(-.5)
    for L in (1,2):
        for j in range(4):
            n=rng.poisson(rho*L*L/2)
            u,v=L*rng.random((2,n));v.sort()
            R=hop(u,v)
            # u'=v and v'=u, in ascending u'=v use left hop v'
            ur,vr=v,u
            assert np.array_equal(R,hop(vr,ur))
            mask=(abs(u-L/2)<L/4)&(abs(v-L/2)<L/4)
            for b in (0.,.5,1.):
                T=R+b*ell*np.eye(n)
                U,s,V=np.linalg.svd(T,full_matrices=False)
                assert np.linalg.norm(T@V[0]-s[0]*U[:,0])<1e-10*max(1,s[0])
                m=sum(s>L/4)
                vals=[L/x for x in s[:6]]
                for z,M in enumerate((np.ones(n),mask)):
                    w=M/np.linalg.norm(M)
                    Q=w[:,None]*np.exp(1j*np.pi/ell*(u-v)[:,None]/2*np.arange(3))
                    assert np.allclose(Q,w[:,None]*np.exp(-1j*np.pi/ell*(ur-vr)[:,None]/2*np.arange(3)))
                    X=V[:m]@Q
                    floor=np.sum((V[:m]*w)**2)
                    data=[floor,*np.sum(abs(X)**2,axis=0),*vals]
                    print(rho,L,j,n,b,z,m,*['%.9g'%x for x in data])
