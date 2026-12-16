"""Agent B, LAW-0204 review. Independent evaluation of the averaged 4D Benincasa-Dowker operator on a spacelike plane wave,
via the past-cone integral in proper time and rapidity. The rapidity integral is done in closed form:
   int_0^inf sinh(eta) sin(a sinh eta) d eta = K_1(a)   (derivative of int cos(a sinh eta) = K_0(a)),
so with L = rho = 1, xi = pi tau^4/24, C(xi) = 1 - 9 xi + 8 xi^2 - (4/3) xi^3:
   I(Z) = 4 pi int_0^inf tau^3 e^-xi C(xi) K_1(k tau)/(k tau) d tau,   k = sqrt(Z),   D(Z) = h (1 - I(Z)),  h = 4/sqrt6.
Checks: D(Z)/Z -> 1 at small Z, and A's five-wave difference sum_i (-1)^i C(4,i) Z_i D(Z_i), Z_i = (1+i) d."""
import mpmath as mp
mp.mp.dps=30
h=4/mp.sqrt(6)
def I(Z):
    k=mp.sqrt(Z)
    f=lambda t: t**3*mp.e**(-mp.pi*t**4/24)*(1-9*(mp.pi*t**4/24)+8*(mp.pi*t**4/24)**2-mp.mpf(4)/3*(mp.pi*t**4/24)**3)*mp.besselk(1,k*t)/(k*t)
    return 4*mp.pi*mp.quad(f,[0,0.5,1,1.5,2,2.5,3,4,6])
D=lambda Z: h*(1-I(Z))
for Z in (mp.mpf('1e-4'),mp.mpf('1e-3'),mp.mpf('1e-2')):
    print("Z=%s  D/Z = %s"%(mp.nstr(Z,3),mp.nstr(D(Z)/Z,10)))
for d in (mp.mpf('0.5'),1,2,4,8,12):
    s=sum((-1)**i*mp.binomial(4,i)*((1+i)*d)*D((1+i)*d) for i in range(5))
    print("d=%-4s five-wave difference = %s"%(mp.nstr(d,3),mp.nstr(s,12)))
