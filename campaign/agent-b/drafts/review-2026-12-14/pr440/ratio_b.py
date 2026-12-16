"""Agent B, LAW-0202 review. Independent quadrature of A's smooth-mesh gravity ratio B/A in the massless fine-pitch limit (r=1/3):
   A ~ <(x-y)^2 z w>,  -B ~ <(x-y)^2 (x+y)/2 w>,  w=(1-(x+y+z)/3)^(-5/2), x=cos th1 etc, th uniform on [0,pi].
The integrable 1/|theta| corner singularity is removed with th=pi*u^2 and Gauss-Legendre in u. Also: the same ratio at finite m (t=1,2,4, m=1)."""
import numpy as np
def ratio(n, m2over2t2=0.0):
    u,wq=np.polynomial.legendre.leggauss(n); u=(u+1)/2; wq=wq/2
    th=np.pi*u**2; jac=2*u            # d(th/pi)/du
    c=np.cos(th)
    x=c[:,None,None]; y=c[None,:,None]; z=c[None,None,:]
    W=(wq*jac); W3=W[:,None,None]*W[None,:,None]*W[None,None,:]
    den=np.maximum(m2over2t2+3-x-y-z,1e-300)**2.5
    d2=(x-y)**2
    A=np.sum(W3*d2*z/den); B=-np.sum(W3*d2*(x+y)/2/den)
    return B/A
for n in (40,60,100):
    print("massless n=%d  B/A = %.12f"%(n,ratio(n)))
for t in (1,2,4):
    print("m=1 t=%d   B/A = %.5f"%(t,ratio(160,1/(2*t*t))))
