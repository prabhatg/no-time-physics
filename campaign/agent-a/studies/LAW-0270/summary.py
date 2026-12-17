import numpy as np
from pathlib import Path
from math import log,log10,sqrt
def load(k,s):return np.loadtxt('waves/'+k+'.'+s).T
print('k hard /m 453.5, H_i /m',6.335476420e-11*sqrt(.5))
print('run validTimes minJ minJfree minJall below_all below_valid')
for tag in ('base','other','box','larger','fine','late'):
    t,uv,j,h,y,z,_=load(tag,'num')
    w=uv<.05
    cut=.22736055969
    print(tag,w.sum(),j[w].min(),y[w].min(),h[w].min(),sum(j<cut),sum(j[w]<cut))
    if tag=='late':continue
    s=load(tag,'evo')
    assert np.all(t==s[0]) and np.allclose(uv,s[3])
    p=s[7,t==1600][0]
    H=6.335476420e-11*sqrt(.5)
    ratio=453.5/p
    print('k50 beta_needed',p,'%.5f'%(log(ratio)/log(1/(H*1600))))
    for row in Path('waves/'+tag+'.fit').read_text().splitlines():
        vals=row.split()
        if vals[1:3]!=['800','1600']:continue
        for label,col in zip(['median','geo','number'],[7,9,12]):
            k=s[{'median':7,'geo':9,'number':11}[label],t==1600][0]
            b=float(vals[col]);dt=log10(H*1600)+log10(453.5/k)/b if b>0 else None
            print('log10_Ht',label,round(dt,3) if dt else 'no-forward-hit')
p=load('fine','num');q=load('late','num')
assert (p[:,-1]==q[:,0]).all()
# A periodic Fourier control without taper. Null standing waves have no
# positive invariant at first order. Squaring the standing wave adds one.
n=64
t=2*np.pi*np.arange(n)/n
k=np.fft.fftfreq(n,1/n)
def power(s):
    amp=np.fft.ifft(np.fft.fft(s,axis=1,norm='forward'),axis=0)
    return (np.maximum(k[:,None],0)*np.maximum(k[:,None]**2-k**2,0)**2*abs(amp)**2).sum()
u=t[:,None]
for name,s,ref in [('uniform',np.cos(u)+0*t,.25),('null',np.cos(u-t),0),
                    ('standing',np.cos(u)*np.cos(t),0),('standing^2',(np.cos(u)*np.cos(t))**2,.5)]:
    val=power(s)
    print(name,'%.10f'%val)
    assert abs(val-ref)<1e-14
