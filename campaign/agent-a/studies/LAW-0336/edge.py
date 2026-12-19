"""One-sided BDJS estimate for each outer end. Mean, per spatial volume."""
import numpy as np
from scipy.special import roots_legendre
from math import factorial,pi
from fractions import Fraction as F
def evaluate(n,rho=65536):
    t,w=roots_legendre(n)
    t=(1+t)/2;w=w/2
    z=rho*pi*t**4/3
    E=np.exp(-z)
    g=(4*z-1)*E
    U=z*(5-4*z)*E
    W=z*z*(4*z-9)*E
    pref=np.sqrt(rho)*10/(3*np.sqrt(3))
    # R(y)/(4pi) and the cone-average H(y) with y=(qt)^2.
    R=[0.];H=[1.]
    for k in range(1,21):
        s=F(2*(-1)**k,factorial(2*k+2))
        L=s/4*(F(1,2*k+1)-F(2,2*k+3)+F(1,2*k+5))
        P=-s/4*(F(1,4*k-2)+F(3,2*k+1)-F(7,4*k+6))
        R.append((k+F(5,2))*L+P)
        H.append(F(12*(-1)**k*(2*k+2),factorial(2*k+3)*(2*k+4)))
    assert R[1]==F(1,90) and H[1]==F(-1,15)
    out=[]
    for q in (0,1,2,4,8):
        y=(q*t)**2
        C=np.polynomial.polynomial.polyval(y,[float(12*a/(2*i+4)) for i,a in enumerate(R)])
        B=np.polynomial.polynomial.polyval(y,list(map(float,H)))
        shear=pref*np.dot(w,U*C)
        trace=pref*np.dot(w,4*g+(4+8*B)*U+4*B*B*W)
        out.append([shear,trace])
    return np.array(out)
if __name__=='__main__':
    low=evaluate(64);a=evaluate(128);ref=evaluate(224)
    print('one-end change 64 to 128 %.4g, 128 to 224 %.4g'%(np.max(abs(low-a)),np.max(abs(ref-a))))
    def normalized(Y):
        return 2*(Y[1:]-Y[0])/np.array([[-.5,1.5]])/np.array([[1],[4],[16],[64]])
    print('normalized change 64 to 128 %.4g, 128 to 224 %.4g'%(np.max(abs(normalized(low)-normalized(a))),np.max(abs(normalized(ref)-normalized(a)))))
    assert np.max(abs(normalized(ref)-normalized(a)))<1e-6
    assert np.max(abs(ref-a))<1e-6
    assert np.max(abs(ref[0]))<1e-8
    print('q, top TT, top conformal, both normalized TT, both normalized conformal')
    for q,row in zip([1,2,4,8],ref[1:]):
        corr=2*(row-ref[0])/np.array([-.5*q*q,1.5*q*q])
        print(q,*['%.9g'%x for x in [*row,*corr]])
