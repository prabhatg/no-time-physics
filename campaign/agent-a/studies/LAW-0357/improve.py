"""Signed TT responses in the normalization of LAW-0356. No input files."""
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

a=1/np.sqrt(2)
oblique=np.array([a,a,0.]),np.array([.5,.5,-1.])
axis=np.array([0.,0.,1.]),np.array([1.,-1.,0.])
body=np.ones(3)/np.sqrt(3),np.array([1/3,1/3,-2/3])
R=.25
def row(q,h=1.,view=oblique):
    n,w=view
    f=quad(lambda t:(1-t*t/4)**6*np.cos(q*t),-2,2)[0]
    r=lambda t:t*t*(1-(t/R)**2)**4
    W=quad(lambda t:r(t)*np.sinc(q*t/np.pi),0,R)[0]/quad(r,0,R)[0]
    s=-(q*q/3)*W*f*w*np.cos(q*h*n)
    return np.array([sum(s),q*q*sum(s),q*q*(s@(n*n)),q**4*sum(s)])
def integrated(q,h,view,N):
    n,w=view
    z,b=leggauss(N)
    F=Polynomial([1,0,-.25])**6
    def time(k):return (2*b*np.cos(q*2*z))@F.deriv(k)(2*z)
    r=(R/2*(z+1))[:,None];u=z[None,:];l=1-(r/R)**2
    rw=b[:,None]*r**2
    wt=rw*(b/2)*np.cos(q*r*u)/np.sum(rw*l**4)
    W=np.sum(wt*l**4)
    def second(k):
        r2=r**2*(k*k*u*u+(1-k*k)*(1-u*u)/2)
        return np.sum(wt*(-8*l**3/R**2+48*r2*l**2/R**4))
    dd=np.array([second(k) for k in n])
    s=w*np.cos(q*h*n)/3
    return np.array([time(2)*W*sum(s),-time(4)*W*sum(s),-time(2)*(s@dd),time(6)*W*sum(s)])

print('q offset response b0 b2 b_axis b4')
for q,prior in [(.5,.00679530193),(1.,.0950689752),(2.,.875875258)]:
    for h in [.5,1.]:
        for v in (oblique,axis,body):
            r=row(q,h,v)
            for N in [20,32]:
                assert max(abs(r-integrated(q,h,v,N)))<1e-9
            if v is oblique:
                print(q,h,*('%.10g'%t for t in r))
                if h==1.:assert abs(r[0]/prior-1.)<1e-8
            else:assert max(abs(r))<1e-11
print('q single-coefficient-calibration opposite null unit rival')
for q in [.5,1.,2.]:
    r=row(q)
    c=r[0];d=r@[1.5,-.5,0.,0.]
    print(q,*('%.10g'%t for t in (-c,0.,c,d)))
    if q==1.:assert abs(d-c)<1e-12
    if q==2.:assert abs(d+c/2)<1e-12
settings=[(1.,1.),(2.,1.),(1.,.5)]
M=np.array([row(q,h) for q,h in settings])
beta=np.array([1.,.125,-.25,0.])
blind=np.array([4.,-5.,0.,1.])
cal=M@beta
assert np.linalg.matrix_rank(M[:,:3])==3
fit=np.linalg.solve(M[:,:3],cal)
assert max(abs(fit-beta[:3]))<1e-9
assert max(abs(M@blind))<1e-11
print('rank, raw condition',np.linalg.matrix_rank(M[:,:3]),'%.8g'%np.linalg.cond(M[:,:3]))
print('recovered',*('%.8g'%x for x in fit))
print('q offset held-out fit truth rival')
for q,h in [(.5,1.),(2.,.5)]:
    r=row(q,h)
    real=integrated(q,h,oblique,32)@beta
    pred=r[:3]@fit
    rival=r@(beta+blind)
    assert abs(real-pred)<1e-9
    if q==.5:assert abs(rival-real)>.01
    else:assert abs(rival-real)<1e-9
    print(q,h,*('%.10g'%t for t in (pred,real,rival)))
