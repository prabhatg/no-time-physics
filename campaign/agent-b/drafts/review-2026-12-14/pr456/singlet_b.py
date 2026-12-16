"""Agent B, LAW-0210 review. Independent quadrature of A's singlet kernel K(k): Int (K-4)/k^2 dk should equal pi^2/4-5,
and the electron-only vacuum-polarization insertion Int K P_D /k^2 dk (A .44734402655; literature .4473430(6)).
This checks the final one-dimensional integrals, not the Dirac-trace reduction that produced K. NUMERICAL (mpmath)."""
from mpmath import mp, mpf, sqrt, asinh, atanh, quad, pi, inf
mp.dps=80
def K(k):
    R=k*k
    return (-k*(R*R-4)*(1-k/sqrt(R+4))/2 + 2*k**3*(R-2)/(R+2+sqrt(R*R+4))
            + 2*(R+2)*(2*asinh(k/2)-asinh(R/2))/k)
def Ksmall(k):  # series K=4+5k^2/6-2k^3+... used near 0 to avoid cancellation
    return 4+5*k*k/6-2*k**3
f=lambda k: (K(k)-4)/k**2 if k>mpf('1e-6') else (Ksmall(k)-4)/k**2
L=mpf(2000)
pts=[0,mpf('1e-6'),mpf('0.01'),mpf('0.1'),1,2,4,10,30,100,300,1000,L]
v=quad(f,pts)-4/L+6/L**4   # tail: (K-4)/k^2 = -4/k^2+24/k^5+O(k^-7)
print("Int (K-4)/k^2 dk =", mp.nstr(v,15), " pi^2/4-5 =", mp.nstr(pi**2/4-5,15), " diff", mp.nstr(v-(pi**2/4-5),3))
def PD(k):
    vv=k/sqrt(k*k+4)
    if vv<mpf('1e-3'):
        return vv**2*(mpf(4)/15)+vv**4*(mpf(16)/105)  # small-v series of P_D: v^2 Int(z^2-z^4/3)(1+z^2 v^2)
    return ((3*vv**2-1)*atanh(vv)/vv**3+1/vv**2-mpf(8)/3)/3
g=lambda k: K(k)*PD(k)/k**2 if k>mpf('1e-6') else 4*PD(k)/k**2
w=quad(g,pts)   # tail beyond L: K P_D/k^2 = O(log k/k^5), below 1e-12
print("electron-only first insertion I =", mp.nstr(w,12), " (A .44734402655; Adkins et al. .4473430(6))")
