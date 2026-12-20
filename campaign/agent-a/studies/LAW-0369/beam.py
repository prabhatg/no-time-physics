"""Retarded paired emission. First-order GR, dimensionless c=b=1."""
import math
from fractions import Fraction as F
import numpy as np
from numpy.polynomial.legendre import leggauss

a, ell = .25, .5
angles = (60, 90, 120, 180)
def geometry(theta):
    x = {60:.5, 90:0., 120:-.5, 180:-1.}[theta]
    return x, math.sqrt(1-x*x)

def integrate(theta, D, W, N, b=1., phase=False):
    c, s = geometry(theta)
    A, B = 1-c, 1+c
    z, weights = leggauss(N)
    # Disk measure 2 rho drho times uniform azimuth.
    rho = (1+z[:,None,None])/2
    angle = math.pi*(1+z[None,:,None])
    x0 = a*rho*np.cos(angle)
    Y = b-a*rho*np.sin(angle)
    h = c*D-s*x0
    d2 = Y**2+(s*D+c*x0)**2
    rw = np.sqrt((W+h)**2+d2)
    uhi = np.clip(W+D-rw, -ell, ell)
    frac = (uhi+ell)/(2*ell)
    u = (uhi-ell)/2 + (uhi+ell)*z[None,None,:]/2
    weight = rho*weights[:,None,None]*weights[None,:,None]/2
    weight = weight*frac*weights[None,None,:]/2
    # First arrival of each conversion front at the unperturbed probe.
    P = D-u-h
    T = (2*D*u-u*u+x0*x0+Y*Y)/(2*P)
    rt = D+T-u
    assert np.all(P>0) and np.all(T<W) and np.all(T>-4)
    assert np.max(abs(rt**2-(T+h)**2-d2)) < 2e-10
    if phase:
        # Integrated potential, before differentiating in b.
        ans = A*np.log((A*W-u)/(A*T-u))+B*np.log((B*W+2*D-u)/(B*T+2*D-u))
        ans -= 2*(np.arcsinh((W+h)/np.sqrt(d2))-np.arcsinh((T+h)/np.sqrt(d2)))
        return float(np.sum(ans*weight))
    # Directional kick, front derivative and source depletion tail.
    dt = Y/P
    forward = dt*A*A/(A*T-u)
    backward = dt*B*B/(B*T+2*D-u)
    shell = -2*dt/rt
    tail = -2*Y/d2*((W+h)/rw-(T+h)/rt)
    return np.array([b*.5*np.sum(q*weight) for q in (forward,backward,shell,tail)])

def recover(kicks):
    out=[]
    for theta, y in zip(angles,kicks):
        c, s = geometry(theta)
        z = ell*s/(1-c)
        aperture = math.atan(z)/z if z else 1
        out.append(y*(1-c)/aperture)
    p,q,r,t=out
    return np.array(out), (t-6*q+8*p)/3, (t+2*p)/3-1.5, r-(t/3+q-p/3)

target = np.array([(1-geometry(t)[0])**2 for t in angles])
print("targets",*target)
for W in (4,.2):
    for D in (8,32,128):
        kicks=[]
        for theta in angles:
            low=integrate(theta,D,W,12)
            detail=integrate(theta,D,W,24)
            y=float(np.sum(detail))
            kicks.append(y)
            delta=max(abs(low-detail))
            finer=integrate(theta,D,W,48)
            refined=max(abs(finer-detail))
            print('W D deg forward backward mass-front mass-tail normalized-kick abs-refine',
                  W,D,theta,*('%.11g'%v for v in (*detail,y,delta)))
            if W==4 and D==8:
                dx=1e-5
                test=-(integrate(theta,D,W,24,1+dx,True)-integrate(theta,D,W,24,1-dx,True))/(4*dx)
                print("phase test absolute error %.10g"%abs(test-y))
                assert abs(test-y)<1e-6
            print("12 vs 24",("FAIL" if delta>=1e-7 else "pass"),"24 vs 48 abs %.3g"%refined)
            assert refined < 1e-8
            if W==4:
                z=ell*geometry(theta)[1]/(1-geometry(theta)[0])
                reference=(1-geometry(theta)[0])*(math.atan(z)/z if z else 1)
                assert abs(reference-detail[0]) < 1e-8
        values,g,m,r=recover(kicks)
        print('K60 K90 K120 K180 g m fourth-residual',*('%.9f'%v for v in (*values,g,m,r)))
        print('largest relative error %.8f uncorrected K60 %.8f'%(max(abs(values/target-1)),.5*kicks[0]))
# Retarded support lower bounds from the plans, independent of unknown amplitude.
w=F(1,10**9)
eps=F(1,10**6)
assert (2*4+F(1,2))**2 < (1-F(1,4))**2*(1/w-1)
assert (8-4)**2>w*(8+4+F(1,2))**2
print('slow earliest time lower bound (even head-on) %.6f'%(((1-a)*math.sqrt(float(1/w-1))-ell)/2))
assert (128+4+F(1,2))**2*w < (1-F(1,4))**2
print('slow all-source lower bound %.6f'%((1-a)/math.sqrt(float(w))-128-ell))
print('fast fractional change',-2*w*eps,'static parallel K',float(eps*(1-w)**2/w))
