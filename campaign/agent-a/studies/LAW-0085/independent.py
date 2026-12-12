"""Independent preparation in a rotated lab basis and charge-resolved detection."""
from math import sin,cos
from cmath import exp
from itertools import product
import numpy as np

def read(i,mode,k,l):
    e,x,v,b = (560+61*i)/1000,(490+57*i)/1000,(790+68*i)/1000,(-1)**i*(370+87*i)/1000
    # Lab basis has w along the first axis.
    w = np.array([1.,0.,0.])
    r = np.array([cos(e),sin(e),0.])
    t = np.array([-sin(e),cos(e),0.])
    a = cos(x)*t-sin(x)*np.array([0.,0.,1.])
    h = np.cross(r,a)
    A,B = cos(x),sin(x)
    if mode=='visible': A = -A
    if mode=='hidden': B = -B
    if mode=='oblique': A,B = -B,-A
    if mode=='rotation': A,B = cos(x+.88),sin(x+.88)
    if mode=='weak':
        z = (exp(.0007j)-1)*(A+B)/2
        A,B = A+z,B+z
    pulse = exp(1j*b)*(cos(v)*r+sin(v)*(A*a+B*h))
    # Resolved AC/DC amplitudes at a finite measurement port.
    paths = [(6,3,1.)]
    for bit in (k,l):
        paths = [(src-j,recv+j-bit,amp*(2*bit-1)**j/2)
                 for src,recv,amp in paths for j in (0,1)]
    data = []
    for z in (1,1j,-1,-1j):
        out = np.zeros((2,10,10,2,3),complex)
        for src,recv,amp in paths:
            for click in (0,1):
                if recv>=2:
                    out[click,src,recv-2*click,src%2]+=amp*w/2
                elif not click:
                    out[click,src,recv,src%2]+=amp*w/np.sqrt(2)
                out[click,src-2,recv+2-2*click,src%2]+=amp*pulse*z*(2*click-1)/2
        data.append([float(np.vdot(y,y).real) for y in out])
    probs = np.array(data)/(3/8 if k==l else 1/8)
    return probs,complex(*(np.diff(probs,axis=1).ravel()[[0,3]]-
                           np.diff(probs,axis=1).ravel()[[2,1]])/2)
