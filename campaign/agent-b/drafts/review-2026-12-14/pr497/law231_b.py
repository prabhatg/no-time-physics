# Agent B independent checks of LAW-0231 (#497), from reply.md and sky/README.md.
import sympy as sp
from mpmath import mp, mpf
mp.dps = 30
z = sp.symbols('z', nonnegative=True)
U = sp.Rational(14425669875899, 49675528125); V = sp.Rational(201251885508884, 49675528125)
f = 3*z/((4*z+1)*(z+1)); h = 3*z/((16*z+1)*(4*z+1))
print("== 1. Kinetic-share bound ==")
print("1 - U f + V h - claimed factor =", sp.simplify(1 - U*f + V*h - (100*z-1329)**2*(7064964*z+625)/(1103900625*(z+1)*(4*z+1)*(16*z+1))))
g2 = mpf('13.2910390806844'); P = mpf('0.443923313481635'); H = mpf('0.0296930900839314')
W = g2*(mpf(U.p)/U.q*P - mpf(V.p)/V.q*H)
print("W >= g^2(UP - VH) =", W, " (A: 114.5413997)  =>  p <= 1/(1+W) =", 1/(1+W), " (A: .008654906401)")
print("== 2. Lensing/dynamics identity (exact, sympy) ==")
q, s, t, Vv, Hh = sp.symbols('q s t V H', positive=True)
A, B = t/(t-s), s/(t-s)
u = 1 + A*q/(q+s) + B*q/(q+t); v = s*t/((q+s)*(q+t))
L = u*Vv + v*Hh; D = ((4*u-1)*Vv + (4*v-1)*Hh)/3
print("4L - 3D - (V+H) =", sp.simplify(4*L - 3*D - (Vv + Hh)))
print("== 3. Coherence u^2/(u^2+h^2 v^2), h=5.4, LAW-0230 poles ==")
sv = sp.Float('13.1779289617', 30); tv = sv/(1-2*sp.Float('0.0086543123993', 30))
for qq in ('0.01', '1', '10'):
    uu = u.subs({s: sv, t: tv, q: sp.Float(qq, 30)}); vv = v.subs({s: sv, t: tv, q: sp.Float(qq, 30)})
    print(f"  q={qq}: C = {float(uu**2/(uu**2 + 5.4**2*vv**2)):.6f}")
print("  (A: .038994, .788364, .998773)")
