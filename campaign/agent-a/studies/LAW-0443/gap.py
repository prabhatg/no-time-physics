"""Exploratory dimensionless finite-shell check of the shifted divergence rule."""
import numpy as np
p=np.array([8,12,6,1])/27
for eta in (0.,.125,.5,2.):
    lam=np.arange(1,5)/2+eta**2
    K=np.diag(np.r_[1.,lam])
    K[0,1:]=K[1:,0]=-np.sqrt(p*lam)
    E,U=np.linalg.eigh(K)
    Z=1/(1+p@(1/lam))
    assert abs(E[0])<1e-12 and abs(U[0,0]**2-Z)<1e-12 and E[1]>eta**2
    for s in (0.02,0.5,3.,-eta**2/2 if eta else 1.):
        numeric=np.linalg.inv(s*np.eye(5)+K)[0,0]
        assert abs(numeric*s*(1+p@(1/(lam+s)))-1)<1e-12
    print('eta %.3f Z %.8f first positive %.8f'%(eta,Z,E[1]))
