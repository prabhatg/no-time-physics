# Agent B independent checks of LAW-0230 (#495), from gravity.md and fit.log parameters.
import sympy as sp
from mpmath import mp, mpf, sqrt, besselk, exp, pi, findroot
mp.dps = 25
s = mpf('13.1779289617'); p = mpf('0.0086543123993'); r = 1-2*p; t = s/r
A = t/(t-s); B = s/(t-s)
print("t = s/r =", t, " (A: 13.4100382829);  A, B =", A, B)
q, S, T = sp.symbols('q S T', positive=True)
Ae, Be = T/(T-S), S/(T-S)
print("1/q - A/(q+s) + B/(q+t) - st/[q(q+s)(q+t)] =", sp.simplify(1/q - Ae/(q+S) + Be/(q+T) - S*T/(q*(q+S)*(q+T))))
for qv in (mpf('0.01'), 1, 10, 100):
    cross = qv*(1/qv - A/(qv+s) + B/(qv+t)); same = qv*(1/qv + A/(qv+s) + B/(qv+t))
    print(f" q={float(qv):6.2f}: relative cross {float(cross):.9f}  same {float(same):.8f}")
k = lambda z: z*besselk(1, z)
print("Kick ratios (same, opposite) at mu b:")
for b in (mpf('.1'), mpf('.5'), 1, 2, 4):
    print(f"  b={float(b)}: {float(1+A*k(b*sqrt(s))+B*k(b*sqrt(t))):.5f}  {float(1-A*k(b*sqrt(s))+B*k(b*sqrt(t))):.6f}")
st = lambda b: 1 + mpf(4)/3*(-A*(1+b*sqrt(s))*exp(-b*sqrt(s)) + B*(1+b*sqrt(t))*exp(-b*sqrt(t)))
print("static slow-body opposite at b=1:", st(mpf(1)), " (A: .60708); zero at", findroot(st, mpf('0.47')), " (A: .47375313)")
G = mpf('3.39927'); M = 1/sqrt(8*pi*G)
print("M sqrt(p) =", M*sqrt(p), " (A: .010065);  sqrt(s)/(M sqrt p) =", sqrt(s)/(M*sqrt(p)), " (A: ~361);  (s M sqrt p)^(1/3) =", (s*M*sqrt(p))**(mpf(1)/3), " (A: .510)")
print("Moments from the tree residue sum: same-leaf weights A at s, B at t, f(s)=3/((1+s)(1+4s)) times s")
f = lambda x, sv: 3*x/((x+sv)*(4*x+sv))  # placeholder, not used
