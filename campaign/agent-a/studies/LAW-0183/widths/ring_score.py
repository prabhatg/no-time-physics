"""Symmetric-pair ratio diagnostic, including thermal images."""
import numpy as np
from scipy.optimize import brentq
from pathlib import Path
import sys
base=Path(sys.argv[1])
def load(n,F,start):
    raw=np.fromfile(base/('ring-%d-%d-%d.dat'%(n,F,start))).reshape(1024,-1)
    z=raw[:,3:].reshape(-1,2,T,2)
    h=z[...,0]+1j*z[...,1]
    r=np.fft.ifft(abs(np.fft.fft(h))**2).real/(T*n)
    assert raw[-1,1]>10
    print('start',start,'mean winding rms moves |E| C1(0)',fmt([raw[:,0].mean(),np.sqrt((raw[:,0]**2).mean()),raw[-1,1],raw[:,2].mean()/(n*T),r[:,0,0].mean()]))
    return r
def estimate(y,t):
    if y[t]<=y[2*t] or y[2*t]<=0:return np.nan
    logcosh=lambda x:np.logaddexp(x,-x)
    return brentq(lambda E:logcosh((T/2-t)*E)-logcosh((T/2-2*t)*E)-np.log(y[t]/y[2*t]),0,64)
def fmt(row):return ' '.join('%.6f'%x for x in row)
def stats(Y,k,t,bs):
    avg=Y.mean(0)
    val=estimate(avg,t)/k
    block=Y.reshape(-1,bs,T).mean(1)
    est=np.array([estimate(v,t)/k for v in (len(block)*avg-block)/(len(block)-1)])
    err=est.std()*np.sqrt(len(block)-1)
    return val,err
for n in ([4,16] if len(sys.argv)>2 else [4,16,32]):
    T=512 if n==32 else 256
    for F in [0,2,5,10,20]:
        print('N F',n,F)
        Z=np.vstack([load(n,F,i) for i in [0,1]])
        print('j t C(t) C(2t) E/k err64 err128 start0 start1')
        for j in [1,2]:
            Y=Z[:,j-1]
            k=j*2*np.pi/n
            for t in [1,2,4,8,16,32,64]:
                print(j,t,fmt([Y[:,t].mean(),Y[:,2*t].mean(),*stats(Y,k,t,64),stats(Y,k,t,128)[1],*[estimate(v.mean(0),t)/k for v in np.split(Y,2)]]))
