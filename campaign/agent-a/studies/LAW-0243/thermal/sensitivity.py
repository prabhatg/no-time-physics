from heat import out
import torque as tr
import numpy as np
f=tr.model(2.e-5,.5)
m=5.43157422
w=m/tr.hc
for gap in (0,-1,1):
    x=f(0,gap)
    y=f(w,gap)
    A=x+y/3
    gain=tr.fit(A)[0]
    def whiten(V):return (V/tr.s).ravel()
    def project(X):
        V=gain[:,None]*X/tr.s
        Q=A/tr.s
        return (V-Q*(np.sum(V*Q,axis=1)/np.sum(Q*Q,axis=1))[:,None]).ravel()
    u=project(y)
    def mass(step):
        return project((f(w*np.exp(step),gap)-f(w*np.exp(-step),gap))/(6*step))
    d=mass(.0001)
    assert np.linalg.norm(d-mass(.00005))<1.e-6*np.linalg.norm(d)
    J=d@d-(d@u)**2/(u@u)
    alternate=gain[:,None]*A
    nx=x/tr.s
    z=alternate/tr.s
    sig=np.linalg.norm(z-nx*(np.sum(z*nx,axis=1)/np.sum(nx*nx,axis=1))[:,None])
    out('gap Ialpha Ilogrange Iprofile sigma_um SNR extrafactor5',gap,u@u,d@d,J,1/(w*np.linalg.norm(d)),sig,5/sig)
out('freqTHz bandwidthMHz',m/4.135667696,1.e6*m/4.135667696*5e-7)
