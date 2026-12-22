# Agent B independent check of the LAW-0403 (#853) redshift forecast: horizon (Hubble-radius) tied g_dagger(z) ~ H(z)
# versus constant g_dagger, at matched baryonic acceleration g_b = 0.1 g_dagger(0), with the RAR interpolation.
import math
from scipy.stats import norm
Om=0.315
H=lambda z: math.sqrt(Om*(1+z)**3+1-Om)
g=lambda gb,gd: gb/(1-math.exp(-math.sqrt(gb/gd)))
gb=0.1
for z in (0.1,0.5,1,2):
    r=math.sqrt(g(gb,H(z))/g(gb,1.0))            # v^2 = g r at fixed radius
    d=math.log(r)
    pw=norm.cdf(abs(d)/0.05-1.959964)+norm.cdf(-abs(d)/0.05-1.959964)
    print("z %.1f  H/H0 %.3f  speed ratio %.4f (%.1f%%)  log diff %.4f  power at 5%% log-speed error %.1f%%"%(z,H(z),r,100*(r-1),d,100*pw))
d=math.log(math.sqrt(g(gb,H(2))/g(gb,1.0)))
print("z=2: log-speed error for 90%% power: %.4f"%(d/(1.959964+1.281552)))
print("== rival increment at y=2 (t=1/3): p = 3 t^2 (1-t)^2 (1-2t)")
from fractions import Fraction as Fr
t=Fr(1,3); print("  p =",3*t**2*(1-t)**2*(1-2*t),"(A: 4/81)")
F0=lambda y: y/(1-math.exp(-math.sqrt(y)))
print("  log-speed difference = 0.5*ln(1+(4/81)/F0(2)) = %.6f (A: .009258)"%(0.5*math.log(1+(4/81)/F0(2))))
