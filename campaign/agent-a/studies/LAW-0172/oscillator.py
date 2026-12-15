"""Cyclic displacement, exact finite matrix exponentials as a convergence test."""
import numpy as np
from scipy.linalg import expm
for z in [.3883727,np.log(2),np.log(3)]:
    n=1/np.expm1(z)
    for dim in [48,96]:
        a=np.diag(np.sqrt(np.arange(1,dim)),1)
        U=expm(.5*(a.T-a))
        w=np.exp(-z*np.arange(dim));w/=w.sum()
        p=U**2*w
        y=z*(np.arange(dim)[:,None]-np.arange(dim)[None,:])
        b=(y*p).sum();v=(y*y*p).sum()-b*b
        ft=(np.exp(-y)*p).sum()
        assert abs(ft-1)<1.e-12
        assert abs(b-.25*z)<1e-6 and abs(v-.25*z*z*(2*n+1))<1e-5
        print('gap,cut,mean,v/2b,IFT %.7g %d %.8g %.8g %.8g'%(z,dim,b,v/(2*b),ft))
