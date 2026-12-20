"""Conditional sharing attack. Reference and alternatives use unchanged responses."""
import numpy as np
from scipy.stats import poisson, binom
from math import factorial
from cmath import exp
n=np.arange(128)
p=poisson.pmf(n,16)
h=np.sign(n-16).astype(float)
h[16]=-p@h/p[16]
assert abs(h[16])<=1 and abs(p@h)<1e-14
print('h(16) %.9f tail %.4g'%(h[16],poisson.sf(127,16)))
a=n[:,None]
b=n[None,:]
c=(1,-9,16,-8)
def F(t):return np.exp(-t)*(1-9*t+8*t*t-4*t**3/3)
def expected(U,z,t):
    e=t/64
    lm=e*(16*z+32*(1+U*(z-1)))
    # Average the shared early and both late streams as tilted Poissons.
    rem=sum(c[j]*sum(binom.pmf(k,b,e)*lm**(j-k)/factorial(j-k)
                     for k in range(j+1)) for j in range(4))*np.exp(-lm)
    W=p[:,None]*p[None,:]*z**a/exp(16*(z-1))
    return np.sum(W*rem)/F(t)-1
def fourier(U,z,t):
    # Extract first four coefficients directly from the full generating function.
    W=p[:,None]*p[None,:]*z**a
    values=[]
    for u in np.exp(2j*np.pi*np.arange(32)/32):
        w=1+t/64*(u-1)
        values.append(np.sum(W*w**b*np.exp(16*(z*w-1)+32*((z-1)+(w-1)+U*(z-1)*(w-1)))))
    return np.dot(c,np.fft.fft(values)[:4])/32/exp(64*(z-1))/F(t)-1
def base(s,z,t): return F(t*(1+s*(z-1)))/F(t)-1
def show(label,Q):
    print('%-14s %+.9f %+.9f %+.9f %+.9f'%(label,Q.real,Q.imag,(Q-Q0).real,(Q-Q0).imag))
models=[('constant',.5),('first',(1+h[:,None])/2),('first reverse',(1-h[:,None])/2),
        ('both',(1+h[:,None]*h[None,:])/2),('both reverse',(1-h[:,None]*h[None,:])/2)]
for t in (.25,1):
    for mult in (1,2):
        z=exp(1j*mult*np.arcsin(3/64))
        Q0=base(.5,z,t)
        print('xi %.2f phase multiplier %d Re Im deltaRe deltaIm'%(t,mult))
        for label,U in models:
            R=expected(U,z,t)
            assert abs(R-fourier(U,z,t))<1e-10
            show(label,R)
            if label=='constant':assert abs(R-Q0)<1e-12
            elif t==1 and mult==1:assert abs(R-Q0)>1e-8
        mix=(base(0,z,t)+base(1,z,t))/2
        show('global mixture',mix)
        if t==1 and mult==1:assert abs(mix-Q0)>1e-8
# Split-window binary witness for the predictive models. Calibrated initial shared law.
def earlylate(U,angle):
    z=exp(1j*angle)
    beta=32*np.sin(angle)
    # Sine means averaged over the early common count, holding a,b fixed.
    A=(z**a*exp(16*(z-1)-1j*beta)).imag
    AB=.5*((z**(a-b)).real-(z**(a+b)*exp(16*(z**2-1)-2j*beta)).real)
    # Sine pair in the late window after marginal recentering.
    def L(v):
        return .5*(np.exp(32*(1-v)*2*(z.real-1))-np.exp(32*(2*(z-1)+v*(z-1)**2)-2j*beta).real)
    P=p[:,None]*p[None,:]
    M=P*L(U)
    return np.array([np.sum(M),np.sum(M*A),np.sum(M*(AB-L(.5)))])
for angle in (np.arcsin(3/64),np.pi/16):
    ref=earlylate(.5,angle)
    print('phase %.9f late, early A times late, centered early pair times late'%angle)
    for name,U in models:
        V=earlylate(U,angle)
        print('%-14s'%name,*('%+.9f'%(x if abs(x)>1e-12 else 0) for x in V))
        if name in ('first','both'):
            j=1 if name=='first' else 2
            width=2 if j==1 else 2*(1+abs(ref[0]))
            starts=int(np.ceil(2*width**2*np.log(20)/(V[j]-ref[j])**2))
            print('sufficient iid starts per simple comparison',starts)
# Robust sign screen under arbitrary count copula.
for t in (.25,1):
    # E[f^2] from two thinnings of the same marks.
    u=t*t/64
    y=t-u
    H=[1-9*y+8*y*y-4*y**3/3,-9+16*y-4*y*y,16-8*y,-8]
    rvar=np.exp(-2*t+u)*sum(u**j*x*x/factorial(j) for j,x in enumerate(H))/F(t)**2-1
    z=exp(1j*np.arcsin(3/64))
    B=abs(z-1)*np.sqrt(128*rvar)/abs(exp(64*(z-1)))
    Q=base(1,z,t)
    print('xi %.2f full imaginary %+.9f B %.9f sufficient s > %.9f'%(t,Q.imag,B,1-(Q.imag/B)**2))
    Ht=1-9*t+8*t*t-4*t**3/3
    slope=t*((-9+16*t-4*t*t)/Ht-1)
    contrast=abs(exp(64*(z-1)))
    gvar=(1-exp(64*(z*z-1)-6j).real)/2
    alpha=8*z.imag*contrast/np.sqrt(gvar)
    beta=abs(slope)/np.sqrt(64*rvar)
    angle=np.arccos(alpha)+np.arccos(beta)
    coef=np.sqrt(gvar*rvar)/contrast
    print('corr g,A %.9f aligned f,B %.9f sharper sufficient s > %.9f'%(alpha,beta,np.sin(angle)))
    for s in (0.,.5,1.):
        lo,hi=sorted([np.sign(slope)*coef*np.cos(q) for q in (
            max(0,np.arccos(s)-angle),min(np.pi,np.arccos(s)+angle))])
        print('corr %.1f limits [%+.9f, %+.9f]'%(s,lo,hi))
        assert lo<=base(s,z,t).imag<=hi
