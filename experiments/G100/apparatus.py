import numpy as np
from scipy.linalg import solve_banded
from base import *
HARD=.02
def field(rho,g0,dx):
    x=np.linspace(-10,10,round(20/dx)+1);inside=(np.abs(x)<6-1e-8).astype(float)
    inside[np.isclose(abs(x),6)]=.5
    rhs=HARD*rho*dx*dx*inside[1:-1]
    rhs[0]-=10*g0;rhs[-1]+=10*g0
    A=np.zeros((3,len(rhs)));A[1,:]=-2;A[0,1:]=1;A[2,:-1]=1
    phi=np.r_[10*g0,solve_banded((1,1),A,rhs),-10*g0]
    return x,-np.gradient(phi,dx)
def cases():
    for name,rho,g0,frame in (("slab_low",.025,.003,0),("slab_high",.06,.003,0),("blank",0,0,0),
                             ("uniform",0,.003,0),("accelerated_support",0,0,-.003)):
        for center in (-.75,1.25):
            for span in (2,4):
                for T in (2,4):yield name,rho,g0,frame,center,span,T
