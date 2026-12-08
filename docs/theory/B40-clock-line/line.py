"""Three lossless line segments. step() accepts a single measured polarity ±1."""
import math
import numpy as np
ID="G188"
CASES=[(n,"three-segments") for n in (3,4,7,10,12)]
NAMES=("transmitted_energy","reflected_energy","stored_energy")
R_LEFT=.78
R_RIGHT=.86
def initial():
    return np.array([0.,0.,0.,0.,0.,0.,0.,0.,1.])
def transfer(sign,angle):
    t0=math.sqrt(1-R_LEFT**2)
    t1=math.sqrt(1-R_RIGHT**2)
    a=np.zeros((9,9))
    a[0,8],a[0,3]=t0*sign*angle,R_LEFT
    a[1,0]=a[2,1]=a[3,4]=a[4,5]=1.
    a[5,2]=R_RIGHT
    a[6,2]=t1
    a[7,3],a[7,8]=t0,-R_LEFT*sign*angle
    a[8,8]=1.
    return a
def step(fields,sign,angle):
    return transfer(sign,angle)@fields
def build(n,theta,case,world="standard",cut=0):
    return initial(),[{-1:transfer(-1,theta),1:transfer(1,theta)}]*n
def decode(rho,n,case):
    return dict(zip(NAMES,(rho[6,6].real,rho[7,7].real,np.trace(rho[:6,:6]).real)))
def worlds():return ("standard",)
