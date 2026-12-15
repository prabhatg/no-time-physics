import numpy as np
from modal import batches
from math import factorial,ceil
W=np.arange(1,16,2)
# For |E^(4)|<=9*4^4 use cubic interpolation on mesh .001. Find extrema of each cubic.
# Lagrange at 0,1/3,2/3,1 normalized to each cell, remainder ≤ M4*d^4/24.
def bound(coeff):
    dx=.001
    t=np.arange(6001)/3000
    V=np.array([(-1)**i*t**(2*i)/float(factorial(2*i)) for i in range(25)])
    samples=coeff@V
    inv=np.linalg.inv(np.vander(np.arange(4)/3,4,increasing=True))
    A,B,C,D=inv@np.stack([samples[i:i+6000:3] for i in range(4)])
    # convex hull property of the four cubic Bernstein controls
    upper=np.max(abs(np.array([A,A+B/3,A+2*B/3+C/3,A+B+C+D])))
    lower=np.max(abs(samples))
    return lower,upper+9*4**4*dx**4/24+54*8**50/factorial(50)
results=[]
for L in (32,64):
    coef=np.zeros((len(W),25))
    delayed=np.zeros(len(W))
    noise=np.zeros_like(delayed)
    absMass=np.zeros_like(delayed)
    for k,w,g in batches(L):
        def average(u):
            a=W[:,None]*u/2
            return np.sinc(a/np.pi)/np.sinc(u/(2*np.pi))
        F=average(k[:,1])*average(k[:,2])
        R=F*(np.cos(6*k[:,0])+np.cos(7*k[:,0]))/2
        absMass+=abs(R)@g.sum(axis=1)
        delayed+=R@(g*np.cos(12*w)).sum(axis=1)
        noise+=(F*np.cos(k[:,0]/2))**2@(w*g/2).sum(axis=1)
        y=g.copy()
        for i in range(25):
            coef[:,i]+=R@y.sum(axis=1)
            y*=w*w
    assert max(absMass)<9+1.e-10
    print('L',L,'width loops early-low early-envelope at12 vacuum-rms reps-for-SE-1e-7 pass')
    res=[]
    for m,C,S,V in zip(W,coef,delayed,noise):
        lo,hi=bound(C)
        ok=(hi<1e-7 and abs(S)>=.001)
        res.append([lo,hi,S])
        print(m,2*m*m,'%.10g %.10g %.10g %.9g %.5g'%(lo,hi,S,np.sqrt(V),V*1e14),ok)
    results.append(np.array(res))
print('size change <1e-8',np.max(abs(results[0]-results[1]))<1.e-8)
