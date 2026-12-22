"""GHz, ns. Power waves normalized to the common 50 ohm reference."""
import numpy as np
from functools import lru_cache
F=np.arange(50,251)/100
N=len(F)
W=2j*np.pi*F
def rms(x):return np.mean(abs(x)**2)**.5
def dot(x,y):return np.vdot(x,y).real
def norm(x):return np.linalg.norm(x)
def fmt(*x):return ' '.join('%.10g'%z for z in x)
def edges(b):
    return [(x if x in 'AB' else x+s,y+('+-'[1-i] if b and x+y=='20' else s))
        for i,s in enumerate('+-') for x,y in ('A0','B1','01','12','13','30','20')]
def line(l):
    t=np.loadtxt(f'line{l}.dat')
    assert np.allclose(t[:,0],F)
    return .90*(t[:,1::2]+1j*t[:,2::2]).reshape(N,2,2).transpose(0,2,1)
def delayfit(p):
    tau=-np.polyfit(F,np.unwrap(np.angle(p[:,1,0])),1)[0]/(2*np.pi)
    z=np.mean(abs(p[:,1,0]))*np.exp(-W*tau)
    a=np.zeros_like(p)
    a[:,1,0]=a[:,0,1]=z
    return tau,a
def blocks(p,sign=1,delay=0,loss=0,phase=0,dual=False):
    # Endpoint delay is half the edge delay. The optional switch phase
    # is at end 2+ and hence counted twice by local reflection there.
    d=np.exp(-W[:,None,None]*np.broadcast_to(delay,(14,))[None,:,None]/2000)
    d=np.repeat(d,2,axis=2)
    d[:,3,1]*=sign*np.exp(-1j*np.radians(phase))
    if dual:d[:,10,1]*=sign
    return p[:,None,:,:]*d[:,:,:,None]*d[:,:,None,:]*(1-np.broadcast_to(loss,(14,)))[None,:,None,None]
@lru_cache(None)
def star(b,tee):
    nodes=sum(map(list,edges(b)),[])+['A','B']
    j=np.zeros((N,30,30),complex)
    for label in sorted(set(nodes)):
        i=np.where(np.array(nodes)==label)[0]
        y=(.01+W*.015) if tee else np.zeros(N)
        j[:,i[:,None],i]=((2/(len(i)+y))[:,None,None]-np.eye(len(i)))*np.exp(-W*.010*tee)[:,None,None]
    return j
def transfer(p,b,tee=False,**kw):
    j=star(b,tee)
    h=blocks(p,**kw)
    # Incoming inner waves = P (Jii incoming + Jie stimulus).
    pj=(h@j[:,:28,:].reshape(N,14,2,30)).reshape(N,28,30)
    x=np.linalg.solve(np.eye(28)-pj[:,:,:28],pj[:,:,28:])
    return j[:,28:,28:]+j[:,28:,:28]@x
def pair(p,b,tee=False,phase=0,**kw):
    a=transfer(p,b,tee,**kw)
    z=transfer(p,b,tee,sign=-1,phase=phase,**kw)
    return a,z
def signal(p,b,tee=False,**kw):
    a,z=pair(p,b,tee,**kw)
    return (z-a)[:,1,0]
def templates(p,tee=False):
    return [signal(p,b,tee) for b in (0,1)]
def projection(y,t):
    a,b=t
    return dot(y-(a+b)/2,b-a)/norm(b-a)
