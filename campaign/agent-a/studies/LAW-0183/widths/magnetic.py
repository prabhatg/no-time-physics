"""Additional magnetic flux control. No conversion to electric flux."""
from math import pi,cos,cosh,sin,asinh,sqrt,log
b=cosh(8*asinh(.10652/2))
def cost(x):return log(b-cos(x))
def K(x):return (b*cos(x)-1)/(b-cos(x))**2
def phase(r,k):return 2*asinh(sqrt(r)*sin(k/2))/k if r>=0 else float('nan')
print('L F angle K/K0 small-k vxy first-mode E/k second-mode E/k MaxwellE/k WilsonE/k')
for L in [16,24,32,48]:
    k=2*pi/L
    for F in [0,2,5,10,20]:
        p=2*pi*F/L**2
        r=K(p)/K(0)
        d=.0001
        assert abs((cost(p+d)+cost(p-d)-2*cost(p))/d**2-K(p))<1.e-6
        print(L,F,*('%.6f'%v for v in [p,r,sqrt(r) if r>=0 else float('nan'),phase(r,k),phase(r,2*k),phase(1,k),phase(cos(p),k)]))
