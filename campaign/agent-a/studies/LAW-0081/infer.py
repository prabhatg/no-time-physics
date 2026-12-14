"""Only calibration data, commanded populations, and intervention readouts."""
import math, cmath
def decode(realPort,imagPort,L):
    if L<=1:return None
    return complex(1-2*realPort,(1-2*imagPort)*L/(L-1))
def lookup(data,L):return decode(data['realPort'],data['imagPort'],L)
def infer(axes,i,j,p,J,h,L):
    if not axes:return None
    anchor=lookup(axes[0,0],L)
    d=abs(anchor)
    if d<.05:return None
    rows=[(i,j,1)] if i>=0 else [(1,1,p),(2,2,1-p)]
    B=K=0j
    for x,y,v in rows:
        left=axes[x,0]
        right=axes[0,y]
        gain=lookup(left,L)*lookup(right,L)/anchor
        B+=v*left['A']*right['C']*gain
        K+=v*gain
    if i>=0:return B,K,None
    def adjusted(current):
        delta=current-(1-d*d)*(2*p-1)
        return B+h*h*(anchor/d)**2*1j*math.sqrt(3)*delta/(2*d)
    return B,K,[adjusted(J+error) for error in (0,-.0002,.0002)]
