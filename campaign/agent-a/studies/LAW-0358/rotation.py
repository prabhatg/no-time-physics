"""Exploratory adversary with identical eigenvalues at every constant X, changing the zero-transfer vertex."""
from math import pi,exp,sqrt,sin,cos
import numpy as np
from scipy.linalg import eigh
v=exp(-1)*(781/840-pi/30)/45
g=-exp(-1)*29/945
for k in [.25,2/(1+v)-.25]:
    z,U=eigh([[1+v,-1],[-1.,1.]],[[1.,-k],[-k,1+k*k]])
    l,h=z;D=np.diag(z)
    G=g*np.outer(abs(U[0]),abs(U[0]))
    p=sqrt(1-l);q=sqrt((4-l-h)**2-4*l*h)/4
    print('k, LL slope, HH slope, mixed vertex',*('%.11g'%x for x in (k,G[0,0],G[1,1],G[0,1])))
    for t in [0,.5,1,2,-1]:
        r=(t-1)*G[0,1]/(h-l)
        def M(x):
            c=cos(r*x);s=sin(r*x);O=np.array([[c,-s],[s,c]])
            return O.T@(D+x*G)@O
        for x in np.linspace(-1,1,401):
            assert np.max(abs(np.linalg.eigvalsh(M(x))-np.linalg.eigvalsh(D+x*G)))<1e-12
        eps=1e-4
        V=(M(eps)-M(-eps))/(2*eps)
        y=t*G[0,1]
        assert np.max(abs(V-[[G[0,0],y],[y,G[1,1]]]))<1e-10
        # on-shell derivative contribution if this were only a change of variables
        restored=y-r*(h-l)
        assert abs(restored-G[0,1])<1e-13
        f=2*q*y*y/(p*G[0,0]**2+2*q*y*y)
        print('factor rate new_mixed restored_mixed phase_angle_per_X',*('%.11g'%x for x in (t,f,y,restored,r)))
    assert np.linalg.norm(G,2)**2/8 < .1
# Check polynomial exchange for s-channel L+ H- with normalized g and M^2=4.
for d in [-.25,0,.125,.25]:
    def A(s):return (1+s*d)**2/(4-s)
    def R(s):return A(s)-(1+4*d)**2/(4-s)
    for x in [1.4,1.5,1.6]:
        assert abs(R(x)-(-2*d*(1+4*d)+d*d*(4-x)))<1e-12
    assert abs(R(1.4)-2*R(1.5)+R(1.6))<1e-12
print('401 static spectra per case, induced kinetic and pole-subtraction controls passed')
