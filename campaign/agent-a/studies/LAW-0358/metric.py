"""Exploratory. A homogeneous spatial strain changes a fixed-coordinate plane source."""
from predict import calibration,I,fmt,project
import numpy as np
from math import pi,sqrt
u,v=.8,16/17
for name,B,F,t in calibration():
    # strain diag(+2,-2,0), spatial wavevector 2 along x. ds/de=8
    L=2*((1-u-v)*F+u*v*B)
    U=2*(F-F@np.linalg.solve(B,F))
    h=np.arange(1,7)*(-1.)**np.arange(6)
    V=np.linalg.cholesky(B)@np.hstack([I,I-2*np.outer(h,h)/(h@h)])/sqrt(2)
    m=np.array([4,5,6,7,8,5,8,7,6,5,4,7]) if name!='single' else np.full(12,6.)
    x=m*m/(m*m+4)
    Y=2*(V*(x*(1-x)))@V.T
    assert all(np.linalg.eigvalsh(A)[0]>-1e-8 for A in [U-Y,Y-L])
    def drive(e,c):
        s=-4*c[0]**2/(1+2*e)-4*c[1]**2/(1-2*e)
        return (V/(1-s/(m*m)))@V.T
    for d,k in [([1,0],1),([0,1],-1),([.5**.5]*2,0)]:
        assert np.max(abs((drive(1e-5,d)-drive(-1e-5,d))/2e-5-k*Y))<1e-8
    # Both matrix endpoints have explicit spectra from the mean x
    J=np.linalg.cholesky(B);R=np.linalg.inv(J)
    d,Q=np.linalg.eigh(R@F@R.T)
    assert min(d)>u-1e-9 and max(d)<v+1e-9
    for A,fr,z in [(L,np.r_[(v-d)/(v-u),(d-u)/(v-u)],np.repeat([u,v],6)),
                   (U,np.ones(6),d)]:
        W=np.tile(J@Q,(1,len(z)//6))*np.sqrt(np.maximum(0,fr))
        for target,c in [(B,1),(F,z),(A,2*z*(1-z))]:
            assert np.max(abs((W*c)@W.T-target))<1e-8
    lo,hi=project(L,U)
    for j in [0,4,5]: print(name,'strain',j,'lo,actual,hi',fmt(lo[j],Y[0,j],hi[j]))
    # linearized probe costs b(angle)/b'(ref), then subtract constant
    def cost(t):return np.log((47-2*np.cos(t))/45)
    for theta,k,z in [(pi/2,1,2/47),(2*pi/3,2,sqrt(3)/24)]:
        assert abs((cost(theta+1e-5)-cost(theta-1e-5))*k/2e-5-z)<1e-9
print('pion single-pole control radius^2 in fm^2, inferred effective mass in GeV')
print(fmt(6*.1973269804**2/.775**2,.1973269804*sqrt(6/.429)))
# Check an independent quadrature for a step phase in once-subtracted Omnes
from scipy.integrate import quad
for s in [-.1,-.25,-1.]:
    f=np.exp(quad(lambda r:s/(r*(r-s)),.775**2,np.inf,epsabs=1e-12)[0])
    assert abs(f-.775**2/(.775**2-s))<1e-10
    print('pion control',s,fmt(f))
