"""Independent quadrature in the Poisson ensemble average."""
from math import pi,exp,sqrt
from scipy.integrate import quad
h=.5
def kernel(s,rho,N=0):
    if s<=0:return 0.
    u=pi*rho*s*s/24
    return exp(-u)*(1 if N==0 else u)
def integrate(s,rho,N=0):
    if s<=0:return 0.
    return 2*quad(lambda y:(h-y)*kernel(s-y*y,rho,N),0,min(sqrt(s),h),epsabs=1e-13)[0]/h**2
print('rho delay scalar, midpoint, continuous, one-interior-point loop, half-time veto direct')
for rho in [96,384,1536]:
    for t in [.96,1.01,1.04,1.08,1.12,1.20]:
        s=t*t-1
        a=kernel(s,rho)
        b=a-kernel(s-h*h,rho)
        c=integrate(s,rho)-integrate(s-h*h,rho)
        e=integrate(s,rho,1)-integrate(s-h*h,rho,1)
        assert (s<=0 and a==b==c==0) or (s>0)
        print(rho,t,*('%.8g'%y for y in (a,b,c,e,c*(t<=.5))))
    # A second rule: require exactly one intervening point. Normalize the peak by exp(1).
    # The link rule turns on instantly, layer one starts at zero and peaks later.
    print('one-interior-point center peak time',rho,'%.7g'%sqrt(1+sqrt(24/(pi*rho))))
