import numpy as np
def samples(rng,T):
    for trial in range(24):
        n=rng.poisson(np.pi*T**4/24)
        depth=T/2*rng.random(n)**.25
        t=np.sort((T/2-depth)*rng.choice([-1,1],n))
        x=rng.normal(size=(n,3))
        x*=((T/2-np.abs(t))*rng.random(n)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
        sep=t[None,:]-t[:,None]
        R=(sep>0)&(sep**2>((x[:,None,:]-x[None,:,:])**2).sum(axis=2))
        L=(R&~(R.astype(float)@R>0)).astype(float)
        assert np.allclose(L,np.triu(L,1))
        # only marked pre-cut horizon crossings
        mol=[]
        for i in np.where((t<0)&(x[:,0]>t))[0]:
            tips=np.flatnonzero(R[i]&(t<0))
            if len(tips)==1:
                j=tips[0]
                if x[j,0]<t[j]:
                    assert L[i,j]==1
                    mol.append((i,j))
        if not mol:
            yield trial,n,mol,None,None,None
            continue
        D=L.T-L
        w,B=np.linalg.eigh(1j*D)
        W=(B*np.maximum(w,0))@B.conj().T
        assert np.max(abs(2*W.imag-D))<1e-10
        V=W.real
        assert np.max(abs(4*V@V+D@D))<1e-8
        degree=(D**2).sum(axis=1)
        yield trial,n,mol,D,V,degree
