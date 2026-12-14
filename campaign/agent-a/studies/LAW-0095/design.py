"""Common apparatus definition. x is S, y is R. Bare, guided and reversed preparations."""
import numpy as np
# label, distances, widths in k, shifts, guide, contact, instrument sign
cases=[
 ('replay',48,48,.18,.24,0,0,'none','normal',1),
 ('far',59,59,.18,.24,0,0,'none','normal',1),
 ('unequal',38,45,.21,.155,.14,-.075,'none','normal',1),
 ('reverse',45,38,.155,.21,-.075,.14,'none','normal',-1),
 ('early',42,56,.18,.24,0,0,'none','normal',1),
 ('late',56,42,.18,.24,0,0,'none','normal',1),
 ('wide',44,44,.29,.32,0,0,'none','normal',1),
 ('A',34,34,.18,.24,0,0,'A','normal',1),
 ('B',34,34,.18,.24,0,0,'B','normal',1),
 ('Bswap',34,34,.24,.18,0,0,'swap','normal',-1),
 ('defect',48,48,.18,.24,0,0,'none','defect',1),
 ('defearly',42,56,.18,.24,0,0,'none','defect',1),
 ('deflate',56,42,.18,.24,0,0,'none','defect',1),
 ('parallel',48,48,.18,.24,0,0,'none','commute',1),
 ('exchanged',48,48,.18,.24,0,0,'none','exchange',1)]
def geometry(H,B):
    x=np.arange(1-H-B,1+H+B)
    w=.75*(np.maximum(0,np.maximum(x,1-x)-H)/B)**2
    return x,w
def shape(k,guide):
    x=-np.cos(k)
    z=-x/2+1j*np.sqrt(1-x*x/4)
    if guide=='R':return (x+.64/z)/(x+.64*z)
    p=[.1,.1,.8] if guide=='A' else [.425,.475,.1]
    a=np.array([.2,.5,.8])
    t=x[None,:]**2-a[:,None]**2
    base=np.prod(t,axis=0)
    N=.25*base+x*x*sum(p[j]*t[(j+1)%3]*t[(j+2)%3] for j in range(3))
    return (x*base+N/z)/(x*base+N*z)
def inputs(case,H,B):
    _,s,r,a,b,dx,dy,f,mode,sign=case
    x,w=geometry(H,B)
    if f=='none':
        def pulse(d,v,shift):
            y=np.exp(-((x+d)*v)**2+1j*(np.pi/2+shift)*x)
            y[(x>0)|(x< -66)]=0
            return (y/np.linalg.norm(y))[None,:]
        return pulse(s,a,dx),pulse(r,b,dy),[1.,1.]
    k=2*np.pi*np.fft.fftfreq(8192)
    def packets(width,dist,name,powers):
        g=np.exp(-.25*((k-np.pi/2)/width)**2+1j*k*dist)
        V=shape(k,name)
        Y=np.stack([np.fft.ifft(g*V**p)[x] for p in powers])
        Y[:,(x>0)|(x< -66)]=0
        norm=np.linalg.norm(Y,axis=1)
        return Y*np.sqrt(len(k))/np.linalg.norm(g),(norm/np.linalg.norm(g)*np.sqrt(len(k)))**2
    X,u=packets(a,s,'R' if f=='swap' else f,[0,0,1,2] if f!='swap' else [0,1,2,2])
    Y,v=packets(b,r,'B' if f=='swap' else 'R',[0,2,1,2] if f!='swap' else [0,1,0,2])
    return X,Y,[u.tolist(),v.tolist()]
def links(mode):
    def rot(a,b,c,d):
        M=np.eye(5)
        for i,j,p in [(a,b,.9),(c,d,.8)]:
            M[i,i]=M[j,j]=np.sqrt(1-p)
            M[j,i]=np.sqrt(p)
            M[i,j]=-M[j,i]
        return M
    S,R=rot(0,1,2,4),rot(0,2,1,3)
    if mode=='exchange': S,R=R,S
    if mode=='commute':R=S.copy()
    return S,R
