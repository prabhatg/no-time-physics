"""Solve the causal delay system. Audit free field energy via positive Fourier modes."""
from kernel import kernel,ft,C2
import numpy as np
pi=np.pi
w=1.5;g=1.;R=4
def evolve(rate):
    dt=1/rate; steps=16*rate+1
    q=np.zeros((steps+1,2)); q[1,0]=dt
    t=dt*np.arange(steps+1)
    K,C=kernel(t,R)
    F=np.zeros_like(q)
    for n in range(1,steps):
        # At n the value of K(0) vanishes and q(0) vanishes.
        k=min(n,2*rate)
        F[n]=K[:k]@q[n:n-k:-1]
        if n>2*rate:
            lo=2*rate;hi=min(n,6*rate)
            F[n]+=C[lo:hi]@q[n-lo:n-hi:-1,::-1]
        F[n]*=g*dt
        q[n+1]=2*q[n]-q[n-1]+dt**2*(g*F[n]-w*w*q[n])
    p=(q[2:]-q[:-2])/(2*dt)
    E=(p*p+w*w*q[1:-1]**2)/2
    inter=-g*(F[1:-1]*q[1:-1]).sum(1)
    assert np.all(C[t<=R-2]==0) and np.all(q[:2*rate+2,1]==0)
    assert E[6*rate-1,1]>1e-9
    print('rate, qR(3), qR(6), peak receiver energy, peak t, null through t=2')
    peak=E[:,1].argmax()
    print(rate,'%.10g %.10g %.10g %.10g %.3g'%(q[3*rate,1],q[6*rate,1],E[peak,1],(peak+1)*dt,np.max(abs(q[:2*rate+1,1]))))
    pad=64*rate
    k=2*pi*np.arange(1,pad//2+1)/64
    z=k*R;W=1.5*(np.sin(z)/z+np.cos(z)/z**2-np.sin(z)/z**3)
    spec=k**4*ft(k)**2/(3*pi**2)*(2*pi/64)
    spec[-1]/=2
    print('self slope, cross slope, static self, static cross, min eigenfactor')
    print('%.10g %.4g %.10g %.10g %.10g'%(sum(spec),spec@W,sum(spec/k**2),(spec/k**2)@W,min(1-abs(W))))
    assert abs(sum(spec)-9)<1e-6 and abs((spec/k**2)@W+float(C2)*(192*pi/945)**2/(4*pi*R**3))<1e-9
    print('t E_source E_receiver E_interaction E_field defect')
    errs=[]
    for j in range(1,17):
        n=j*rate
        s=q[:n+1].copy();s[-1]*=.5
        Q=np.fft.rfft(s,axis=0,n=pad)[1:]*dt
        FW=g*g/4*spec@((1+W)*abs(Q[:,0]+Q[:,1])**2+(1-W)*abs(Q[:,0]-Q[:,1])**2)
        err=E[n-1].sum()+inter[n-1]+FW-.5
        errs.append(abs(err))
        if j in (2,4,6,8,16):
            print(j,'%.10g %.10g %.10g %.10g %.8g'%(*E[n-1],inter[n-1],FW,err))
    print('max absolute defect on integer times %.9g'%max(errs))
    assert rate<256 or max(errs)<.001
for rate in [64,128,256]:evolve(rate)
