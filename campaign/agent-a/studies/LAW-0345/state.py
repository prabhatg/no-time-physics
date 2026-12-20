"""Exact predicted statistics checked against truncated unitary evolution."""
from math import exp,cos,log,pi
from pathlib import Path
import numpy as np
from scipy.linalg import expm

def displacement(d,b):
    a=np.diag(np.sqrt(np.arange(1,d)),1)
    return expm(b*a.T-np.conj(b)*a)

def test(d,raw):
    n=np.arange(d)
    dn=n[:,None]-n[None,:]
    err=0
    e=np.eye(d)
    print('dimension',d)
    print('s state mean variance k3 k4 p_negative p_zero p_miss100')
    for s in (0,.5,1.,2.):
        z=1j*(1-np.exp((-s+1j)*8))/(s-1j)/np.sqrt(2) if s else 0
        lam=abs(z)**2
        M=abs(displacement(d,z))**2
        for name,p,mean,f2 in [('vacuum',e[0],0,0),('Gibbs',2.**(-n-1),1,2),
                               ('one',e[1],1,0),('mixed',(.75*e[0]+.25*e[4]),1,3)]:
            a=M*p[None,:]
            pk=np.bincount((dn+d-1).ravel(),weights=a.ravel(),minlength=2*d-1)
            k=np.arange(1-d,d)
            mu=k@pk
            var=(k-mu)**2@pk
            cumulants=np.array([mu,var,(k-mu)**3@pk,(k-mu)**4@pk-3*var**2])
            v=(2*mean+1)*lam
            expected=[lam,v,lam,v+6*lam**2*(f2-2*mean**2)]
            err=max(err,max(abs(cumulants-expected)),abs(pk.sum()-1))
            if name=='Gibbs':
                err=max(err,max(abs(pk[d-1::-1]-pk[d-1:]*2.**(-n))))
            neg=pk[:d-1].sum()
            print(s,name,*('%.9f'%x for x in [*cumulants,neg,pk[d-1],(1-neg)**100]))
            for i,r in zip(k,pk):
                if r>1e-15:raw.append('%g %s %d %.12g'%(s,name,i,r))
    assert err<1e-10,err
    print('all cumulants normalization and Gibbs bounds passed <1e-10')
    for dimension in (32,64):
        U=displacement(dimension,1.)
        m=np.arange(dimension)
        for chi in (0.,1.,.5):
            E=m+.5*chi*m*(m-1)
            psi=U.T@(np.exp(-2j*pi*E)*U[:,0])
            energy=E@abs(psi)**2
            target=0 if chi in (0,1) else 3-2*exp(-2)
            assert abs(energy-target)<1e-10,(energy,target)
            print('opposite kicks dimension',dimension,'chi',chi,'residual %.10f'%energy)
raw=['s state net_quanta probability']
test(64,raw)
Path('state.dat').write_text('\n'.join(raw)+'\n')
