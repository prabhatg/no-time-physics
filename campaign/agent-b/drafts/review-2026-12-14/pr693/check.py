import numpy as np
from scipy.integrate import quad
print("1. Equal-mass pair: uniform density, m=M r^3/R^3, p_r = alpha rho (1-r^2/R^2); dlnN/dr=(m+4 pi r^3 p_r)/(r(r-2m))")
M,R=1.0,10.0;rho=3*M/(4*np.pi*R**3)
def N0(a):
    f=lambda r:(M*r**3/R**3+4*np.pi*r**3*a*rho*(1-r**2/R**2))/(r*(r-2*M*r**3/R**3))
    I,_=quad(f,1e-12,R,epsabs=1e-14,epsrel=1e-13)
    return np.sqrt(1-2*M/R)*np.exp(-I)
a0,a1=N0(0),N0(.05)
print(f"   surface {np.sqrt(1-2*M/R):.6f}; central alpha=0 {a0:.6f}, alpha=.05 {a1:.6f}, ratio {a1/a0:.8f}")
L,_=quad(lambda r:1/np.sqrt(1-2*M*r**2/R**3),0,R);print(f"   proper radius {L:.5f} (same for both, metric g_rr fixed)")
print()
print("2. Min over PSD M of max |M-K|, K=[[1,1],[1,0]]: need (1+t)t >= (1-t)^2 -> t=1/3")
import itertools
best=9
for t in np.linspace(0,1,100001):
    if (1+t)*t>=(1-t)**2: best=t;break
print("   numerical t* =",round(best,5),"; eigenvalues of K:",np.round(np.linalg.eigvalsh([[1,1],[1,0]]),5))
print("   K is indefinite: one negative eigenvalue, the trace (conformal) mode. A PSD response cannot match it.")
print()
print("3. Null focusing: r''(lambda) = -4 pi G r T, so r is concave; phi=r^2 has phi''=2r'^2+2 r r'' which can stay positive.")
