from modal import batches
from math import log
import numpy as np
times=np.array([0,.25,1,2,4,8,12,16,24.])
for L in [8,16,32,64]:
    legs=np.array([0,1,3,6,7])
    out=np.zeros((len(times),len(legs),4))
    static=gap=exc=0
    for k,w,g in batches(L):
        mu=np.divide(.5*g,w,out=np.zeros_like(w),where=w>0)
        static+=mu.sum()/2
        gap+=(g/2).sum()
        exc+=(mu*(w>np.pi)).sum()
        M=np.cos(k[:,0,None]*legs)
        for i,t in enumerate(times):
            sin=np.sin(w*t)
            cos=np.cos(w*t)
            fields=np.stack((2*mu*sin,g*cos,mu*(1-cos),g*(1-cos)),axis=2)
            out[i]+=M.T@fields.sum(axis=1)
    print('L',L,'sigma %.10f kick %.10f above-pi-mu %.10f'%(static,gap,exc))
    print('t offset A E')
    for i,t in enumerate(times):
        for h,l in enumerate(legs):
            print('%g %d %.12g %.12g'%(t,l,*out[i,h,:2]))
        print('mean67 %g %.12g %.12g'%(t,*out[i,3:,:2].mean(axis=0)))
    print('t phase visibility work old-est derivative-est')
    for i,t in enumerate(times):
        a,e,b,h=out[i,0]
        # sin((t+1)w)-sin((t-1)w)=2 sin(w)cos(tw)
        old=0
        for k,w,g in batches(L):
            old+=(.5*g*np.sinc(w/np.pi)*(1-np.cos(w*t))).sum()
        assert abs(h-2*(gap-e/2))<1e-9
        print('%g %.10g %.10g %.10g %.10g %.10g'%(t,a/2,np.exp(-b),h,old,2*gap-e))
    print('N charge V impulse delay1 H')
    for N in [1,2,4,16,64]:
        for q in (1,2):
            print(N,q,'%.12g %.10g %.10g'%(np.exp(-static*q*q/N),gap*q*q/N,out[2,0,3]*q*q/N))
    if L>=32:
        assert max(abs(out[:,3:,1].mean(axis=1)))>1.e-6
        assert abs(out[0,3:,1]).max()<1e-10
