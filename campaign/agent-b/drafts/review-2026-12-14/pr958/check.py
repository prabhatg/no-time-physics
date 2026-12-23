"""Agent B replay of LAW-0452 (#958). Own code."""
import numpy as np, sympy as sp
from math import sqrt
print("== 1. isotropic elastic medium: c_L/c_T = sqrt((lam+2mu)/mu); dilatation-centre displacement scale mu/(lam+2mu)")
for lam,lab in ((6,"loop rule (A)"),(1,"Cauchy / locked segments")):
    r=sqrt(lam+2); d=1/(lam+2)
    print("   lam = %d mu (%s): c_L/c_T = %.5f, displacement %.5f = (c_T/c_L)^2 = %.5f"%(lam,lab,r,d,1/r**2))
print("   A: 2.82843 and 0.125020 (relaxed), 1.73174 and 0.333372 (locked): one observable, not two")
print("== 2. two centres of dilatation in an infinite isotropic medium do not attract (Eshelby)")
x,y,z=sp.symbols('x y z'); R=sp.sqrt(x*x+y*y+z*z); u=[x/R**3,y/R**3,z/R**3]
div=sp.simplify(sum(sp.diff(u[i],v) for i,v in enumerate((x,y,z))))
print("   u = r/r^3 outside the core: trace of strain (div u) =",div,"-> a second dilatation centre, which couples to pressure, feels no force")
print("== 3. polarization under a rotation by theta about the wave vector")
th=0.3; Rz=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1]])
e_plus=np.array([1,1j,0])/sqrt(2)
v=Rz@e_plus; print("   shear displacement (x+iy): picks up phase of size %.4f = theta (helicity 1)"%abs(np.angle(np.vdot(e_plus,v))))
T=np.outer(e_plus,e_plus); T2=Rz@T@Rz.T
print("   transverse-traceless strain e+ e+: picks up phase of size %.4f = 2 theta (helicity 2, needed for gravity)"%abs(np.angle(np.vdot(T.flatten(),T2.flatten()))))
print("== 4. B^{IJ} = e^I ^ e^J in four dimensions has C(4,2) = %d components (A: six oriented area records)"%(4*3//2))
