"""Independent quadrature check for a comoving hard edge. Units Angstrom, km/s."""
from math import exp,log,sqrt,pi
from scipy.integrate import quad
a,b=5008.24/4960.295,6585.27/6549.86
L=8208.
x=L/sqrt(b)
corners=((1,x,4960.295,a),(1,a*x,6549.86,b),(-1,b*x,4960.295,a),(-1,x,6549.86,b))
def flux(w,q,v):
    cut=299792.458*log(L/w)/v
    t=max(-13,min(13,cut))
    def gaussian(u):return exp(-u*u/2)/sqrt(2*pi)
    return q*quad(gaussian,-13,t,epsabs=1.e-14)[0]+quad(gaussian,t,13,epsabs=1.e-14)[0]
print("Unit gain, hard comoving edge with Gaussian intrinsic widths")
print("Exact monochromatic closure %.9f"%log(4960.295/6549.86))
for v in [100,200,300,500,1000]:
    D=sum(s*log(flux(r*w,w/e,v)/flux(w,w/e,v)) for s,w,e,r in corners)
    print("%d %.9f"%(v,D))
print("Solar motion shift Angstrom %.5f"%(L*369.82/299792.458))
print("Dust differential optical depth %.5f"%(abs(log(4960.295/6549.86))/(1-1/a)))
