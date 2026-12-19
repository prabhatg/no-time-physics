import numpy as np
from scipy.special import k1
from scipy.integrate import quad
from scipy.optimize import brentq
phase=2*np.pi*np.arange(128)/128
x=phase[None,:];t=phase[:,None]
E=2*np.cos(x)*np.cos(t)
B=2*np.sin(x)*np.sin(t)
en=(E*E+B*B)/2
S=E*B
p=(E*E-B*B)/2
def test(name,a,b):
    gap=np.max(abs(a-b))
    print(name,'maximum abs error',gap)
    assert gap<1e-10
# E_y, B_z gives T_yy=-p, swapped E_z, -B_y gives +p
test('density',en,1+np.cos(2*x)*np.cos(2*t))
test('normalFlux',S,np.sin(2*x)*np.sin(2*t))
test('halfShear',p,np.cos(2*x)+np.cos(2*t))
test('meanShear',p.mean(0),np.cos(2*x))
test('trace',-en+en-p+p,0.)
def deriv(a,axis):
    k=np.fft.fftfreq(len(phase),1/len(phase))
    w=(1j*k).reshape((-1,1) if axis==0 else (1,-1))
    return np.fft.ifft(np.fft.fft(a,axis=axis)*w,axis=axis).real
test('energy conservation',deriv(en,0)+deriv(S,1),0)
test('momentum conservation',deriv(S,0)+deriv(en,1),0)
# 16 pi G = 1. The common energy density does not enter polarization differences.
h=(np.cos(2*x)-np.cos(2*t))/4
test('waveEquation',deriv(deriv(h,0),0)-deriv(deriv(h,1),1),p)
test('spatialCurvature',-deriv(deriv(h,1),1),np.cos(2*x))
test('compensatingSupport',p+(-p),0.)
def F(u):return (1+u)*np.exp(-u)
def ray(u):return u*k1(u)
def integral(u):
    # z/r=w, dw=b² dz/r³
    a,err=quad(lambda w:F(u/np.sqrt(1-w*w)),0,1,epsabs=1e-12,epsrel=1e-12,limit=300)
    assert err<1e-10
    return a
for b in [.01,.3,1]:
    for m in [.05,1,4]:
        a=integral(b*m)
        print('impact mass projected K1',b,m,a,ray(b*m))
        assert abs(a-ray(b*m))<1e-9
r=lambda m,r0:.75*ray(.01*m)/F(m*r0)
m=brentq(lambda m:r(m,1)-1,.01,2)
print('unequal filters, mass, apparent ratio, alternate orbit, matched ratio',m,r(m,1),r(m,2),.75*ray(.01*m)/integral(.01*m))
assert abs(r(m,1)-1)<1e-10
lower=(1.96*2.3-2.1)*1e-5/2
print('constant PPN only, deficit, lower massless fraction, upper scalar fraction',lower,1-4*lower,lower)
