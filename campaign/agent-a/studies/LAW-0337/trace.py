"""Phase-averaged conformal Hessian of the Poisson mean BD action."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import math
import numpy as np
from scipy.special import roots_legendre,spherical_jn
from scipy.integrate import quad

def rule(n):
    x,w=roots_legendre(n)
    return (1+x)/2,w/2

def form(a,b):
    # a and b are squared half-phases in the rest diamond.
    f=1.; power=1.; h=1.
    for n in range(1,21):
        power=power*b
        h=a*h+(n+1)*power
        f=f+((-1)**n*24/math.factorial(2*n+4))*h
    return f

def independent(A,B):
    def fn(u):
        x=B*(1-u)
        ball=3*spherical_jn(1,x)/x if x else 1.
        return 4*(1-u)**3*np.cos(A*u)*ball
    return quad(fn,0,1,epsabs=1e-13,epsrel=1e-13)[0]

def comparison():
    err=0
    for B in (.01,.3,1.,2.,3.,4.):
        for A in (0.,.2*B,.7*B,B):
            err=max(err,abs(form(A*A,B*B)-independent(A,B)))
    # Majorant for terms after the last included n; successive ratio < .01.
    n=21
    tail=24*((n+1)*(n+2)//2)*16**n/math.factorial(2*n+4)/.99
    assert err<1e-10 and tail<1e-20
    print('rest integrals within 1e-10, series tail at most %.5g'%tail)

def kernel(z):
    e=np.exp(-z)
    return (e*(1-9*z+8*z*z-4*z**3/3),
            e*z*(-10+25*z-12*z*z+4*z**3/3),
            e*z*z*(35-49*z+16*z*z-4*z**3/3))

def study(N,M):
    t,w=rule(N);u,g=rule(M)
    T=t[:,None];r=T*t[None,:]
    k=np.pi/24
    V=k*(T*T-r*r)**2
    measure=4*np.pi*T*r*r*w[:,None]*w[None,:]
    dv=(1-T)*measure
    B0=(T*T-r*r)[:,:,None]
    rz=(r[:,:,None]*u)**2
    moments=[]
    for q in [1,2,4,8]:
        a=q*q*rz/4
        f=form(a,a+q*q*B0/4)
        C=np.cos(np.sqrt(a))
        def avg(A):
            return np.sum((A-1)*g,axis=-1)
        moments.append([avg(C*C),avg(C*f),avg(f*f)])
    out=[]
    for rho in (1,16,256,4096,65536):
        pref=4/np.sqrt(6*rho)
        F,F1,F2=kernel(rho*V)
        zero=pref*(4*rho-rho**2*np.sum(dv*(16*F+20*F1+4*F2)))
        # Integrate uniform scaling twice by parts on the time axis.
        end=kernel(rho*k*(1-t*t)**2)[0]
        alt=pref*(4*rho-rho**2*(np.sum(measure*(4-2.25*T)*F)+np.pi*np.dot(w,t*t*end)))
        for q,(cc,cf,ff) in zip([1,2,4,8],moments):
            delta=-pref*rho**2*np.sum(dv*(16*cc*F+16*cf*F1+4*ff*F2))
            out.append([rho,q,zero,zero+delta,delta,delta/(1.5*q*q),alt])
    return np.array(out)

if __name__=='__main__':
    comparison()
    low=study(96,10); rows=study(192,16)
    def error(a,b):
        return abs(a[:,5]-b[:,5]).max()
    print('96x10 to 192x16 max normalized change %.4g'%error(low,rows))
    if error(low,rows)>1e-6 or abs(rows[:,2]-rows[:,6]).max()>1e-6:
        ref=study(320,20)
        print('192x16 to 320x20 max normalized change %.4g'%error(rows,ref))
        assert error(rows,ref)<1e-6
        rows=ref
    assert abs(rows[:,2]-rows[:,6]).max()<1e-6
    print('homogeneous rescaling within 1e-6')
    print('rho q homogeneous full subtracted normalized')
    for row in rows:
        print('%d %d %.9g %.9g %.9g %.9g'%tuple(row[:6]))
    print('positive',bool(np.all(rows[-4:,5]>0)),'5 percent',bool(np.all(abs(rows[-4:,5]-1)<.05)))
