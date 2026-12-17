"""Two canonical fields in a flat FLRW background. GeV. N=H0*time until matching surface."""
from math import *
from scipy.integrate import solve_ivp
import numpy as np
M=2.435e18; f=sqrt(M*.938272); a=.002030978105; b=.01755384599; G=1555848.307
H=G**2/(sqrt(3)*M); q=b*f*f/(4*M*M); C=8*(1-q)*(M*a/f**2)**2
S=3*H*H*a; D=.0755**4/(a*S); J=.042**4; trace=4*J/(sqrt(6)*M*S)
R=f/a; edge=2.5; rel=(a/M)**2; nat=.00041351610496
def align(t):
    t=remainder(t,2*pi)
    p=t/4.9
    for j in range(4):
        h=asin(.30*sin(p))
        p-=(4*p+3*h-t)/(4+.9*cos(p)/cos(h))
    return (120*cos(p)+300*sqrt(1-(.30*sin(p))**2))/420,-30*sin(p)/420
def terms(r,t,d,cut,j):
    z=(r/R)**2
    F=1-q*z-(1-q)*z*z
    g,gp=align(t)
    smooth=max(0.,r/edge-1) if cut else 0.
    fac=d*exp(-smooth**2)
    amp=d*edge*(1+sqrt(pi)/2*erf(smooth)) if smooth>0 else d*r
    w=amp/r*(1-z)**2
    radial=fac*(1-z)**2-4*z*(1-z)*amp/r
    cold=D*z*z
    V=-r*w*g + cold*(1-cos(t))+j*r*sin(t)
    gr=F*r*(b+C*r*r)+radial*g-4*cold*(1-cos(t))/r-j*sin(t)
    gt=w*gp-cold*sin(t)/r-j*cos(t)
    return F*F+rel*V,gr,gt
