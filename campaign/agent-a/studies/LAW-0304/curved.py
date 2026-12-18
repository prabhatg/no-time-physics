"""Signed homogeneous transform on de Sitter. Composite numerical winding only."""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
from math import pi,sqrt,exp,log1p
q=.5333424668627;U=.3440434108371;D=sqrt(6)/4;c=sqrt(6)/(2*pi)
def trace(h,n,m):
    # u=exp(-hT). w=delta*x, x_max=sinh²(hT/2)/delta.
    r=4;delta=sqrt(1.5/pi)*h*h/r**2
    A=4*r*r*delta/(sqrt(6)*h**4)
    xg,wg=roots_legendre(m)
    z=(xg+1)/2
    dt=24/n
    def block(t):
        u=np.exp(-t)
        L=np.sinh(t/2)**2/delta
        edge=np.minimum(12,L)
        # endpoint square root removed for L<=12
        x=edge[:,None]*(1-z**2)
        w=x*delta
        v=2*(np.log1p(w)-w/(1+w))/delta**2
        f=(3-4*v)*np.exp(-v)
        return A*u*(-np.expm1(-t))*edge*((np.sqrt(np.maximum(0,1-x/L[:,None]))*f)@(wg*z))
    v=np.concatenate([block(dt*np.arange(j+1,j+1+n//64)) for j in range(0,n,n//64)])
    K=np.r_[0.,v]
    # Numerical imaginary axis. Zero pad for resolution.
    N=16*n; F=dt*np.fft.rfft(K,N)
    omega=np.arange(len(F))*2*pi/(dt*N)
    ratio=1/(2*h*h*(D+F[0].real+c*log1p(U*F[0].real)))
    print('h n m, dc, ratio, min kernel, variation',h,n,m,'%.9g %.9g %.5g %.6g'%(F[0].real,ratio,v.min(),np.abs(np.diff(K)).sum()))
    assert abs(ratio-{.1:.96430,.25:.87010,1:.42121}[h])<1e-4
    for shift in [q,1/U]:
        Z=shift+F
        arg=np.unwrap(np.angle(Z))
        i=abs(Z).argmin()
        print('shift, winding proxy, max step, closest |Z|, omega in lk^-1, final |F|','%.5g %.5g %.6g %.7g %.7g %.5g'%(shift,-arg[-1]/pi,max(abs(np.diff(arg))),abs(Z[i]),h*omega[i],abs(F[-1])))
    return F
for h in [.1,.25,1]:
    L=trace(h,2**15,64)
    F=trace(h,2**16,96)
    print('grid discrepancy %.7g'%max(abs(L-F[:len(L)])))
