# Agent B new result for LAW-0230: split the coherence deficit into a q^0 part (energy, fixed by the soft limit)
# and a q^2 part (improvement couplings, free). Model: species i with record amplitude r_i at mass s_i,
# gravity amplitude r_i (1 + a_i Q) where a_i is the improvement-to-charge ratio, plus hidden energy h_j seen by gravity only.
import sympy as sp
from mpmath import mp, mpf
mp.dps = 20
Q = sp.symbols('Q', positive=True)
n = 3
r = sp.symbols('r1:4', positive=True); s = sp.symbols('s1:4', positive=True); a = sp.symbols('a1:4', real=True)
pw = [r[i]**2/(Q+s[i]) for i in range(n)]
R = sum(pw); M = sum(pw[i]*(1+a[i]*Q) for i in range(n)); G = sum(pw[i]*(1+a[i]*Q)**2 for i in range(n))
# Exact identity: R G - M^2 = Q^2 * sum_{i<j} pw_i pw_j (a_i - a_j)^2
lhs = sp.expand(R*G - M**2)
rhs = sp.expand(Q**2*sum(pw[i]*pw[j]*(a[i]-a[j])**2 for i in range(n) for j in range(i+1, n)))
print("R G - M^2 - Q^2 sum_{i<j} p_i p_j (a_i-a_j)^2 =", sp.simplify(lhs - rhs))
print("So with no hidden energy, 1 - C(Q) = Q^2 Var_p(a) / E_p[(1+aQ)^2] exactly: zero at Q=0, quadratic at small Q.")
h, sh = sp.symbols('h s_h', positive=True)
Gh = G + h/(Q+sh)
C0 = sp.limit(M**2/(R*Gh), Q, 0)
print("With hidden energy h at s_h, C(0) =", sp.simplify(C0), " i.e. 1 - C(0) = hidden share of G(0)")
print("== Numerical example: five-mass weights, scalars a=xi_S/s, fermions a=0 ==")
xs = [0.5,1,2,4,8]; S=[64,0,84,0,2]; D=[0,64,0,11,0]
def coh(Qv, xiS, hid=0.0, shid=50.0):
    Rv=Mv=Gv=0.0
    for i in range(5):
        for wt, a in ((S[i], xiS/(4*xs[i])), (D[i], 0.0)):
            if wt == 0: continue
            p = wt/(Qv+4*xs[i]); Rv+=p; Mv+=p*(1+a*Qv); Gv+=p*(1+a*Qv)**2
    Gv += hid*Rv*(4*xs[0])/(Qv+shid)*(Qv+4*xs[0])/(4*xs[0]) if hid else 0.0
    return Mv*Mv/(Rv*Gv)
for xiS, hid in ((1/6, 0.0), (1.0, 0.0), (0.0, 0.01), (1/6, 0.01)):
    row = [f"{1-coh(q, xiS, hid):.3e}" for q in (0.0, 0.1, 1.0, 10.0)]
    print(f" xi_S={xiS:.3f} hidden={hid}: 1-C at Q=0,.1,1,10 ->", row)
