"""Predictions use ideal calibration contacts; a separate spinor evaluates each trajectory."""
import math
from functools import lru_cache
import numpy as np

@lru_cache(None)
def axis(tilt):
    # Reference +y probe, unitary +0.31 rad pulse, measured x and z quadratures.
    x = -math.sin(tilt)*math.sin(.31)
    z = math.cos(tilt)*math.sin(.31)
    fit = math.atan2(-x,z)
    return math.cos(fit),math.sin(fit)

def spin(word,tilt,method):
    if method=='forecast':
        x,y,z=0.,0.,1.
        for n,s in word:
            nx,nz=axis(tilt*n)
            a=.31+.26*s
            c,b=math.cos(a),math.sin(a)
            proj=nx*x+nz*z
            x,y,z=x*c-nz*y*b+nx*proj*(1-c),y*c+(nz*x-nx*z)*b,z*c+nx*y*b+nz*proj*(1-c)
        return (x,y,z)
    u,v=1.+0j,0j
    for n,s in word:
        eps=n*tilt;nx,nz=math.cos(eps),math.sin(eps)
        half=(.31+.26*s)/2
        c,b=math.cos(half),math.sin(half)
        u,v=(c-1j*b*nz)*u-1j*b*nx*v,-1j*b*nx*u+(c+1j*b*nz)*v
    c=u.conjugate()*v
    return 2*c.real,2*c.imag,abs(u)**2-abs(v)**2

JX=np.array([[0,1,0],[1,0,1],[0,1,0]],complex)/np.sqrt(2)
JY=np.array([[0,-1j,0],[1j,0,-1j],[0,1j,0]])/np.sqrt(2)
JZ=np.diag([1.,0.,-1.])
@lru_cache(None)
def kick(n,s,tilt,q):
    # On spin 1/2 Jz^2 is scalar; this term changes no Bloch component there.
    a=.31+.26*s
    H=a*(math.cos(n*tilt)*JX+math.sin(n*tilt)*JZ)+n*q*(JZ@JZ)
    vals,vecs=np.linalg.eigh(H)
    return (vecs*np.exp(-1j*vals))@vecs.conj().T

def ensemble_one(word,tilt,q):
    u=np.array([1.,0.,0.],complex)
    for n,s in word:
        u=kick(n,s,tilt,q)@u
    return tuple(float(np.vdot(u,j@u).real) for j in (JX,JY,JZ))

def derivative(word):
    phase=0.; slope=0.
    for n,s in word:
        angle=.31+.26*s
        slope+=n*(math.cos(phase)-math.cos(phase+angle))
        phase+=angle
    return slope
