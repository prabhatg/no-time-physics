"""Analytic transfer independent of the single-collision matrices."""
from math import sqrt, cos, pi, comb
import numpy as np

def rates(R,t,chi,phi):
    p=1/(1+2*R);r=p*R;u=p*t;v=r*t;h=1-u-v
    h2=h-r*(2-t-2*sqrt(1-t)*cos(phi))*(1-chi*chi)
    return u,v,h,h2

def coeffs(L,u,v,h,N):
    # Coefficients of D_n(z). Use polynomial arithmetic to form the continuant.
    a=np.array([1.]);b=np.array([1.,-h])
    for _ in range(2,L):
        b,a=np.convolve(b,[1.,-h])-np.pad(u*v*a,(2,0)),b
    values=[0.]*(N+1)
    for n in range(L,N+1):
        values[n]=(u**L if n==L else 0)-sum(b[i]*values[n-i] for i in range(1,len(b)))
    return np.cumsum(values)

def eventual(L,R,t,chi,phi):
    u,v,h,h2=rates(R,t,chi,phi)
    P=1/sum(R**j for j in range(L))
    a,b=1.,1-h2
    for _ in range(2,L):a,b=b,(1-h2)*b-u*v*chi*chi*a
    return P,chi*(u*chi)**(L-1)/b/P

def calibration(L,R,t,chi,phi,N):
    u,v,h,h2=rates(R,t,chi,phi)
    hit=coeffs(L,u,v,h,N)
    phase=coeffs(L,u*chi,v*chi,h2,N)
    # Independently enumerate the scalar probability flow to check the exit times.
    live=np.zeros(L+1);live[1]=u;rows=[]
    for n in range(1,N+1):
        rows.append([live[-1],live[0],sum(live[1:-1]),6*live@np.arange(L+1)])
        y=live.copy();y[1:-1]=0
        for j in range(1,L):
            y[j-1:j+2]+=live[j]*np.array([v,h,u])
        live=y
    return hit,phase,np.asarray(rows)
