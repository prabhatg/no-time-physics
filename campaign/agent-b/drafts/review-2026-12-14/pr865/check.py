"""Agent B independent checks of LAW-0407 (#865)."""
import math, itertools
from fractions import Fraction as F
# SO(10) in the orthonormal basis: rho = (4,3,2,1,0); positive roots e_i +- e_j (i<j)
rho = [4,3,2,1,0]
roots = [(i,j,s) for i in range(5) for j in range(i+1,5) for s in (1,-1)]
def dim(l):
    num = F(1); den = F(1)
    for i,j,s in roots:
        a = (l[i]+rho[i]) + s*(l[j]+rho[j]); b = rho[i] + s*rho[j]
        num *= a; den *= b
    return num/den
def C2(l): return sum(F(x)*(F(x)+2*r) for x,r in zip(l,rho))
def T(l): return dim(l)*C2(l)/90          # normalized so T(10) = 1
reps = {'10':[1,0,0,0,0], '16':[F(1,2)]*5, '45':[1,1,0,0,0], '54':[2,0,0,0,0], '126':[1,1,1,1,1], '210':[1,1,1,1,0], '2772':[2,2,2,2,2]}
for n,l in reps.items(): print(f"{n:>5s}: dim {dim(l)}, T {T(l)}")
# one-loop asymptotic-freedom budget for Spin(10) with 3 families of 16 (Weyl): b0 = 11/3 T(45) - 2/3 sum T(Weyl) - 1/6 sum T(real scalars)
b_gauge = F(11,3)*T(reps['45']); b_ferm = F(2,3)*3*T(reps['16'])
print(f"budget for real-scalar index: {(b_gauge-b_ferm)*6}  (A: <152)")
print("standard route 126 (complex, real index 70) + 45 (8) + real 10 (1):", 2*T(reps['126'])+T(reps['45'])+1, "< 152")
print("Z4-center route 2772 complex: real index", 2*T(reps['2772']), "+45 ->", 2*T(reps['2772'])+8)
# one-loop SM unification prediction for alpha_s (A's inputs, GUT-normalized)
a1, a2 = 59.0100152, 29.5799746; b1, b2, b3 = 41/10, -19/6, -7
t = (a1-a2)*2*math.pi/(b1-b2); aU = a1 - b1*t/(2*math.pi); a3 = aU + b3*t/(2*math.pi)   # 1/alpha_i(MZ) = 1/alpha_U + b_i t/(2 pi)
print(f"log10(MU/MZ) {t/math.log(10):.3f}, 1/alphaU {aU:.3f}, alpha_s(MZ) predicted {1/a3:.5f} vs FLAG 0.1183(7)")
