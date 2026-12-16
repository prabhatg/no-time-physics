# Agent B new result for LAW-0229: a coherence test for a shared source coupling.
# Euclidean (spacelike) exchange at Q>0: R(Q)=int drho_r/(Q+s), G(Q)=int drho_g/(Q+s), M(Q)=int drho_m/(Q+s),
# where the 2x2 matrix [[drho_r, drho_m],[drho_m, drho_g]] is positive semidefinite (positivity of the joint spectral weight).
import sympy as sp
from mpmath import mp, mpf, sqrt, quad, log, inf
mp.dps = 25
print("== 1. Lagrange identity (exact, sympy) ==")
a = sp.symbols('a1:4', real=True); b = sp.symbols('b1:4', real=True)
lhs = sum(x**2 for x in a)*sum(y**2 for y in b) - sum(x*y for x, y in zip(a, b))**2
rhs = sum((a[i]*b[j]-a[j]*b[i])**2 for i in range(3) for j in range(i+1, 3))
print("(sum a^2)(sum b^2)-(sum ab)^2 - sum_{i<j}(a_i b_j - a_j b_i)^2 =", sp.expand(lhs-rhs))
print("So C(Q)=M^2/(R G) <= 1, with C=1 at every Q iff drho_m = sqrt(drho_r drho_g) with drho_g/drho_r constant (rank one, one shared coupling).")
print("== 2. Z3: a positive 2x2 weight cannot exceed the bound ==")
try:
    import z3
    r, g, m = z3.Reals('r g m'); sol = z3.Solver()
    sol.add(r >= 0, g >= 0, r*g - m*m >= 0, m*m > r*g)
    print("PSD and m^2 > r g:", sol.check(), "(unsat expected)")
except Exception as e:
    print("z3 not run:", e)
print("== 3. Five-mass spectrum: shared coupling gives C=1; a hidden gravitating component lowers it ==")
B = 8*log(2)/3
S = [64,0,84,0,2]; D = [0,64,0,11,0]; xs = [mpf('0.5'),1,2,4,8]
def dnu(sv):
    t = mpf(0)
    for i in range(5):
        v2 = 1-4*xs[i]/sv
        if v2 <= 0: continue
        v = sqrt(v2); t += S[i]*v**5 + D[i]*v**3*(5-2*v2)
    return t/(30*B)
brk = [2, 4, 8, 16, 32, 64, 200, inf]
R = lambda Q: quad(lambda s: dnu(s)/(Q+s), brk)
for eps, sh in ((mpf('0.01'), mpf(50)), (mpf('0.01'), mpf(4)), (mpf('0.05'), mpf(50))):
    print(f" hidden weight {eps} x (total visible weight) as an atom at s={sh}:")
    Wv = quad(dnu, brk[:-1]+[mpf(10)**6])  # visible weight up to a large cutoff (dnu grows, so cap it)
    for Q in (mpf('0.1'), 1, 10, 100):
        Rq = R(Q); Gq = Rq + eps*Rq*(Q+2)/(Q+sh)  # hidden atom normalised to eps of visible R at Q=-2 reference
        C = Rq*Rq/(Rq*Gq)
        print(f"   Q={float(Q):7.1f}  C(Q)={float(C):.6f}  deficit 1-C={float(1-C):.3e}")
print("== 4. Two independent channels with different spectral shapes: C(Q) varies with Q ==")
# record sees atom at s1 only; gravity sees s1 and s2; mixed sees s1 only
for Q in (0.1, 1, 10, 100):
    s1, s2, w = 13.29103908, 1.0, 0.2
    Rq = 1/(Q+s1); Gq = 1/(Q+s1) + w/(Q+s2); Mq = 1/(Q+s1)
    print(f"   Q={Q:6.1f}  C={Mq*Mq/(Rq*Gq):.6f}")
print("== 5. Statistics: attempts to see a coherence deficit delta at z=3 if each attempt gives M,R,G with unit-normalised noise sigma ==")
for delta in (1e-2, 1e-3):
    for sigma in (1.0, 0.1):
        # var of C-hat ~ (2 sigma^2)(1/M^2 + ...) ~ 6 sigma^2 for unit-normalised responses (delta method, independent noise)
        N = (3/delta)**2*6*sigma**2
        print(f"   delta={delta:g} sigma={sigma:g}: N ~ {N:.3g}")
