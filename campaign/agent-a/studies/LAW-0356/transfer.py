"""Exploratory use of the first signed moment to identify the kinetic rival."""
import numpy as np
from scipy.linalg import eigh
from math import pi,exp
from scipy.stats import norm
p=781/840-pi/30
q=exp(-1)/2
dp=-29/21;h=.35
def test(n,k):
    t=np.arange(n)*2*pi/n
    a,b=[x.ravel() for x in np.meshgrid(t,t,indexing='ij')]
    m=np.fft.fftfreq(n)*n
    der=np.fft.ifft((1j*m)[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0).real
    T=-h*h*(der@der)/2
    # M inverse on angle coordinates is [[1+k^2,k],[k,1]].
    H=(1+k*k)*np.kron(T,np.eye(n))+np.kron(np.eye(n),T)-k*h*h*np.kron(der,der)
    W=np.log((47-2*np.cos(a))/45)
    H[np.diag_indices(n*n)]+=q*p*W+1-np.cos(a-b)+.25*(1+np.cos(2*b))
    E,R=eigh(H,driver='evd');d=E-E[0];z=R[:,0]
    f=R.T@(q*dp*W*z);y=R.T@(np.cos(b)*z)
    js=(z*z)@(q*p*2*np.sin(a)/(47-2*np.cos(a))*np.sin(b))
    m1=(f*y)@d;r=-h*h*dp/p*js/2
    assert abs(r)>1e-5
    yy=(y*y)@d;ss=(z*z)@(np.sin(b)**2)
    estimate=-m1/yy*ss/(dp/p*js)
    out=[js,m1,m1/r,abs(m1/r-k),d[1],(f*y)@d**3,yy,ss,estimate]
    return out
print('n k JsinB m1 k_inferred abs_error gap m3 yy ss ratio')
for k in [0.,.25,1.,-.5]:
    for n in [17,25,33]:
        out=test(n,k)
        print(n,k,*('%.9g'%x if abs(x)>1e-11 else '0' for x in out))
    assert out[3]<1e-7 and abs(out[-1]-k)<1e-7
    if k==1:
        print('m1 sigma for approx 80pct fixed alternatives','%.8g'%(abs(out[1])/(norm.ppf(.975)+norm.ppf(.8))))

print('orientation ratio inferred coupling with incidence input, only its approximate uncertainty')
for eta in [-.552626333,-.569514159,-.535738507]:
    print('%.9g'%(dp/p/(3*eta)))
print('analog dephasing ratio and exponent, conditional shape mark transfer')
for g in [np.log(47/45),.0279626769]:
    t=(g/np.log(47/45))**2
    print('%.9g %.9g'%(t,t*9.839079021e-69))
