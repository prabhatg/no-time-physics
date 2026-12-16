# Independent zero-energy critical couplings for the two regulated potentials, and the cutoff thresholds
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def uprime_inf(g, V, Y):
    # zero-energy s-wave: u''=-g V u, u(0)=0,u'(0)=1; bound state appears when u' at large y crosses zero
    sol = solve_ivp(lambda y,z:[z[1], -g*V(y)*z[0]], [1e-12,Y], [1e-12,1.0], rtol=1e-12, atol=1e-14)
    u,up = sol.y[:,-1]
    return up
gauss = lambda y: np.exp(-y*y)
yuk = lambda y: np.exp(-y)/y
gG = brentq(lambda g: uprime_inf(g,gauss,12), 2.0, 3.5, xtol=1e-12)
gY = brentq(lambda g: uprime_inf(g,yuk,60), 1.2, 2.2, xtol=1e-12)
print(f"Gaussian critical g = {gG:.6f}  (A: safe 2.68, bound at 2.69)")
print(f"Yukawa   critical g = {gY:.6f}  (A: safe 1.677, bound at 1.69; literature 1.6798)")
# thresholds in physical units: tower unit from M_P = sqrt(B/2pi) tower units = 1.22089e19 GeV
B = 8*np.log(2)/3; MP_tu = np.sqrt(B/(2*np.pi)); tu = 1.22089e19/MP_tu
m = 0.51099895e-3/tu; alpha = 1/137.035999; C = 43.59818447
Lam = gG*np.sqrt(np.pi)/(2*m*alpha*C)          # tower units
print(f"Gaussian onset Lambda = {Lam/MP_tu:.5e} M_P  (A: safe up to 6.06090e23, deep state from 6.08564e23)")
eta = C*(m*alpha)**2/gY**2
print(f"Yukawa onset eta = {eta:.5e}  (A: safe from 4.25732e-49, deep state below 4.18915e-49)")
