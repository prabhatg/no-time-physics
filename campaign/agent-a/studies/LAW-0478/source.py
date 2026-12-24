"""Independent finite-source transfer for LAW-0478. No experimental observations."""
from math import pi,sinh,cosh,exp,log10
hbarc=1.973269804e-7 # eV m
h=4.135667696e-15 # eV s
Mn=939.56542e6 # eV
muHe=1.0746175e-26 # J/T magnitude
K=hbarc**3/(4*Mn**2)  # eV m^3 per alpha
N=9e21
D=.1
R=.0354
R2=.012
alpha=1e-10
def ff(x):
    if abs(x)<.02:return 1+x*x/10+x**4/280+x**6/15120
    return 3*(x*cosh(x)-sinh(x))/x**3
def axis(d,L,n=.87):
    x=d/L
    return 2*K/h*alpha*N*n*n*exp(-x)*(x*x+2*x+2)/d**3*ff(R/L)*ff(R2/L)
def trace(d,L,n=.87):
    return axis(d,L,n)*(d/L)**2/((d/L)**2+2*d/L+2)
print("K %.10g eV m^3; uncompensated axial 3He B %.10g T"%(K,2e-7*muHe*N/D**3))
print('lambda cm, mass microeV, Vasilakis Fig4 estimated 1 sigma alpha, axial nHz, trace nHz, alpha/18pHz scale for axis')
for L,py in [(.03,None),(.05,744),(.10,785),(.15,795),(.2,818),(.3,837),(1e30,854)]:
    old=10**(-4-(py-651.5)/38.66) if py else float('nan')
    print('%.6g %.5g %.2g %.6g %.6g %.4g'%(L*100,hbarc*1e6/L,old,axis(D,L)*1e9,trace(D,L)*1e9,alpha*18e-12/axis(D,L)))
assert abs(2*K/h*alpha*N*.87**2*2/D**3/axis(D,1e30)-1)<1e-12
L=.1
x=D/L
Y=axis(D,L)
ev=1.602176634e-19
analytic_force=Y*h/2*ev/D*(3+x**3/(x*x+2*x+2))
fd=-(axis(D+1e-6,L)-axis(D-1e-6,L))/(2e-6)*h/2*ev
assert abs(fd/analytic_force-1)<1e-8
print('10 cm, alpha=1e-10, axial gradient N per polarized receiver %.7g; 1e20 detector %.7g N'%(analytic_force,analytic_force*1e20))
print('isovector source and receiver scale factor',round((.897/.87)**2,6))
print('magnetic fraction for 10 cm, alpha=1e-10 %.7g'%(Y/(2e-7*muHe*N/D**3*32.434e6)))
