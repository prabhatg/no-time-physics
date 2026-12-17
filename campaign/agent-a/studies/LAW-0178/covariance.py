"""Spectral and time-domain check of the two quantizations. q,p convention."""
import numpy as np
from scipy.linalg import expm
from math import sqrt,asin,log,pi,cos,sin
gen=np.random.default_rng(178038)
J=np.array([[0.,1.],[-1.,0.]])
R=np.array([[1.,0.],[0.,-1.]])
eye=np.eye(2)
samples=[.001,.125,.5,1/sqrt(2),sqrt(.75)]
devs=[]
print('s omega Npp flag_plus flag_minus beta norm_2H_error')
for j,s in enumerate(samples+list(gen.uniform(.01,.86,size=128))):
    t=s*s
    a=sqrt(1-t)
    h=s*a
    w=2*asin(s)
    G=np.array([[t,-t],[-t,1]])
    step=np.array([[1-4*t,2.],[-2*t,1.]])
    N=h/2*np.linalg.inv(G)
    C=N+.5j*J
    assert abs(np.linalg.det(N)-.25)<1e-11
    assert np.linalg.eigvalsh(C)[0]>-1e-11
    assert np.max(abs(step.T@G@step-G))<1e-13
    assert np.max(abs(step@J@step.T-J))<1e-13
    assert np.max(abs(step@N@step.T-N))<1e-11
    assert np.max(abs(expm(w/h*J@G)-step))<1e-11
    trial=np.linalg.norm(expm(2*J@G)-step)
    # Recover the flag step from its two generating vectors.
    B=np.array([s,a]); A=np.array([1.,0.])
    U=R@(eye-2*np.outer(B,B))
    v=(eye+1j*(U-U.T)/2)@A
    f,g=(1+sin(w))**2/2,(1-sin(w))**2/2
    if j<len(samples):
        print('%.9f %.9f %.9f %.9f %.9f'%(s,w,N[1,1],f,g),
              format(log(f/g)/w,'.7f') if g>1e-24 else 'infinite',format(trial,'.9g'))
    for n in range(13):
        z=np.exp(-1j*w*n)
        prop=np.linalg.matrix_power(step,n)
        K=prop@C
        err=abs(K[1,1]/N[1,1]-z)
        devs.append(err)
        assert err<1e-10 and np.max(abs(K-z*C))<1e-10
        assert abs(v.conj()@np.linalg.matrix_power(U,n)@v-(z*f+z.conjugate()*g))<1e-10
    # compare canonical return and real projection for arbitrary flags
    flag=gen.normal(size=2)
    u=np.array([B@flag/s,A@flag])
    assert np.max(abs(step@u-np.array([B@U@flag/s,A@U@flag])))<1e-11
print('canonical and flag comparisons',len(devs),'below 1e-10',max(devs)<1e-10)
# A zero harmonic with unfixed p is a free drift, not a normalizable oscillator vacuum.
print('zero harmonic q,p after 64 returns',np.linalg.matrix_power(np.array([[1,2],[0,1]]),64)[:,1].tolist())
