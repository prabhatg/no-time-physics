"""Exploratory offset-independent diagnostic. Relies on forward charged propagation."""
import numpy as np
import sys
from pathlib import Path
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from score import jk,energies,show,rays,scaling,free
def test(c):
    G=energies(c)[:,:4,:].reshape(len(c),2,2,3)
    w=c[:,4:7,:]
    u,v=w[:,:,1:4],w[:,:,2:5]
    E=np.log(np.where((u>0)&(v>0),u/v,np.nan))
    d=(E[:,1:]-E[:,:1])[:,:,None,:]
    x,y=d[:,0],d[:,1]
    p,q=G[:,0]**2,G[:,1]**2
    D=x*q-y*p
    N=x*y*(y-x)
    V=N/D
    mass=(V*p-x*x)/(2*x)
    ok=(y>x)&(x>0)&(V>0)&(mass>=0)
    return np.stack([D-N,np.where(ok,np.sqrt(V),np.nan),np.where(ok,mass,np.nan)],axis=-1)
for L,T in [(8,12),(12,12),(16,12),(12,20)]:
    q=np.array([scaling(k,L)[1] for k in rays])
    energies0=np.r_[np.repeat(free(q),2),free(.04),free(q+.04)]
    tx=np.arange(T//2+1)
    for hot in [-1,0,1]:
        tag=f'{L}-{T}-{hot}'
        if hot<0:
            c=np.cosh((T/2-tx)*energies0[:,None])[None,:,:]
            a=test(c)[0]
            s=np.zeros_like(a)
        else:
            c=np.hstack([np.loadtxt(Path(sys.argv[1])/(tag+'.'+k)) for k in ['magnet','charge']])
            c=c.reshape(len(c),10,-1)
            a,s=jk(c,test)
            v=c.copy();v[:,4:7]*=np.exp(-.1*tx)
            assert np.allclose(test(c.mean(0,keepdims=True)),test(v.mean(0,keepdims=True)),equal_nan=True)
        for j in range(2):
            for k in range(3):
                print(tag,'ab'[j],k+1,*[show(x,y) for x,y in zip(a[j,k],s[j,k])])
