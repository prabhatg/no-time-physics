"""Operational forecasts. Only measured overlaps, charge and writer factor."""
import numpy as np
from math import log,sqrt
N=2**26
delta=sqrt(2*log(2*65536/.01)/N)
eps=sqrt(2)*delta
def disk(a,b,c,q,e):
    # Overlaps are projected to the closed unit disk before use.
    low=lambda v:max(0,abs(v)-e)
    unc=lambda v:sqrt(max(0,1-low(v)**2))
    gap=unc(b)*unc(c)
    least=max(0,low(b)*low(c)-gap)
    return abs(q)*(3*e+min(1,abs(a)+e)*gap+unc(a)*sqrt(max(0,1-least**2)))
def estimate(A,B,C,p,q,e=eps):
    def clip(v):
        x=np.array(v)
        return x/np.maximum(1,abs(x))
    A,B,C=map(clip,[A,B,C])
    j=np.argmax(abs(A[:2]))
    a,b,c=A[j],B[j,j],C[j]
    old=abs(q)*(2*e+np.sqrt((1-max(0,abs(a)-e)**2)*(1-max(0,abs(c)-e)**2)))
    d=dict(old=q*a*c,oldR=old,chain=q*a*b*c,chainR=disk(a,b,c,q,e))
    dp=delta/2 if e else 0
    if p-dp<.10:return d
    z=(C[:2]-C[2:])/2
    d['matrix']=q*(A[:2]@B@z)/p
    d['diag']=q*(A[:2]@(np.diag(B)*z))/p
    # Measured error norms <= sqrt(2)e,2e,sqrt(2)e. True factors <=1.
    d['matrixR']=abs(q)*((1+np.sqrt(2)*e)**2*(1+2*e)-1+dp)/(p-dp)
    return d
