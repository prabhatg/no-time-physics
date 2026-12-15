"""Neutral shell pair on a flat compact connection, coarse units."""
import numpy as np
from itertools import product
from functools import lru_cache
from numpy.polynomial.legendre import leggauss
pi=np.pi
q=2/3
K=1.5
m=.1
rays=[(0,0,0),(1,0,0),(1,1,0),(2,0,0),(2,2,0)]
def code(v):return ''.join(map(str,v))
def B(k,c=1):
    return np.prod(1-q*c*c*np.sin(k/2)**2,axis=-1)
def line(k,c=1):
    b=B(k,c)
    d=K*q*b/2
    E=np.arccosh(1+(m*m+K*(1-b))/d)
    return E,d
def den(E,T,u):
    r=np.exp(-E*T)
    return 1+r[...,None]**2-2*r[...,None]*np.cos(u)
def linecost(theta,L,T,u):
    # theta [M,3]. Sum log determinant over temporal and spatial modes.
    modes=np.indices((L,)*3).reshape(3,-1).T
    p=(theta[:,None,:]+2*pi*modes[None])/L
    E,d=line(p)
    a=T*(np.log(d/2)+E).sum(axis=1)
    return a[:,None]+np.log(den(E,T,u)).sum(axis=1)

def principal(x):return (x+pi)%(2*pi)-pi
@lru_cache(maxsize=5)
def grid(J):
    x,w=leggauss(J)
    x=np.r_[-1-x,1+x]*pi/2
    w=np.tile(w/4,2)
    i=np.indices((2*J,)*3).reshape(3,-1).T
    return x[i],w[i].prod(axis=1)
def cost(theta,L,T,u,isotropic=True):
    # Parity in each spatial coordinate, and cubic permutations.
    x=np.round(np.abs(principal(theta)),13)
    if isotropic:x=np.sort(x,axis=1)
    y,idx=np.unique(x,axis=0,return_inverse=True)
    return np.vstack([linecost(y[i:i+128],L,T,u) for i in range(0,len(y),128)])[idx]
def sea(theta,L,T,u,vol,shift=None):
    if shift is None:log=-2*cost(theta,L,T,u)
    else:log=-cost(theta+shift,L,T,u)-cost(theta-shift,L,T,u)
    x=log.max()
    W=np.exp(log-x)*vol[:,None]/len(u)
    Z=W.sum()
    return W/Z,x+np.log(Z)

def weight(theta,n,L,T,u,W,c=1,equal=False):
    # Equal sharing. Odd n means common pi per odd direction in the valence flavors.
    p=np.asarray(n)*pi
    a,d=line((theta+p)/L,c)
    b,e=line((theta-p)/L,c)
    norm=1/(d*e*np.sinh(a)*np.sinh(b))
    t=np.arange(5)
    if equal:
        E=a+b
        C=(np.exp(-E[:,None]*t)+np.exp(-E[:,None]*(T-t)))/(-np.expm1(-E[:,None]*T))
    else:
        x=W/(den(a,T,u)*den(b,T,u))
        s=x.sum(axis=1)
        # Return conditional correlations for later averaging over space angles.
        z=(x@np.cos(u))/s
        def terms(a):
            x=np.exp(-a[:,None]*t)
            y=np.exp(-a[:,None]*(T-t))
            r=np.exp(-a[:,None]*T)
            return x-r*y,y-r*x
        f,g=terms(a)
        h,i=terms(b)
        C=(f*h+g*i+(f*i+g*h)*z[:,None])*(s/W.sum(axis=1))[:,None]
    return C*norm[:,None]
def energies(C):
    return np.arccosh((C[...,1:3]+C[...,3:5])/(2*C[...,2:4]))
def values(theta,L,T,u,W,angles=None,equal=False,c=1):
    x=theta if angles is None else angles
    return np.array([W.sum(1)@weight(x,n,L,T,u,W,c,equal) for n in rays])
def speed(C,L):
    E=energies(C)
    p=np.array(rays[1:])*pi/L
    photon=4*np.arcsinh(np.linalg.norm(np.sin(p/4),axis=1))
    k=np.linalg.norm(p,axis=1)
    gap=np.sqrt(E[1:]**2-E[0]**2)/2
    a=(np.cosh(E[0]/2)+2)/(np.cosh(E[1:]/2)+2)
    qhat=(1-a**(1/(p>0).sum(axis=1)[:,None]))/np.sin(p[:,0,None]/2)**2
    return np.stack((gap/k[:,None],gap/photon[:,None],np.sqrt(qhat/q)),axis=-1)
def scan(L,T,J,nt):
    theta,v=grid(J)
    u=2*pi*np.arange(nt)/nt
    W,Z=sea(theta,L,T,u,v)
    C=values(theta,L,T,u,W)
    return theta,v,u,W,Z,C
