"""Agent B independent checks of LAW-0405 (#859) and A's direction audit."""
import math, itertools, random
from fractions import Fraction as F
from scipy.stats import norm
import numpy as np, sympy as sp

# 1. Cs/Rb contrast from CODATA 2022 inputs and AME2026 masses (values as quoted by A, checked against the AME excerpt)
rRb, srRb = 4.59135925890e-9, 0.00000000065e-9
rCs, srCs = 3.0023694721e-9, 0.0000000012e-9
for tag, ARb, ACs, VRR, VCC, VRC in [
    ("2022", 86.9091805291, 132.9054519585, 6.5**2, 8.6**2, 0.1032*6.5*8.6),
    ("2026", 86.909180528, 132.905451957, 42.467896, 74.920227, 6.4535747)]:
    lnR = math.log(ACs*rCs) - math.log(ARb*rRb)
    vm = (VRR/ARb**2 + VCC/ACs**2 - 2*VRC/(ARb*ACs))  # (nano-u / u)^2 = ppb^2
    vr = (srRb/rRb*1e9)**2 + (srCs/rCs*1e9)**2
    sd = math.sqrt(vm + vr)
    print(f"{tag}: 1e9 ln R = {lnR*1e9:.4f} ppb, mass SD {math.sqrt(vm):.4f}, total SD {sd:.4f}, pull {lnR*1e9/sd:.2f}, at 2.5x {lnR*1e9/(2.5*sd):.2f}")

# 2. Crossed design power (two-sided 5%), s = .20 ppb per cell, m = .0935, f = .10
z = norm.ppf(0.975)
pw = lambda d, sd: norm.cdf(d/sd - z) + norm.cdf(-d/sd - z)
s, m, f = 0.20, 0.09352, 0.10
print(f"species mean SD {math.sqrt(s*s+m*m+f*f):.4f} power {pw(1, math.sqrt(s*s+m*m+f*f)):.4f}; interaction SD {2*s:.3f} power {pw(1, 2*s):.4f}; s for 90% interaction {1/(2*(z+norm.ppf(.9))):.5f}")
# a 2.33 ppb effect, either cause, in the crossed design
print(f"power to attribute the historical 2.33 ppb to species vs apparatus in the crossed design at s=.20: {pw(2.33, math.sqrt(s*s+m*m+f*f)):.6f}")

# 3. Rank criterion: conserved weights = left null space of the transfer matrix
def conserved(rows, n):
    M = sp.Matrix(rows) if rows else sp.zeros(0, n)
    return M.nullspace() if rows else [sp.eye(n)[:, i] for i in range(n)]
one = [[-1, 1, 1, -1]]                     # pair swap (1,4)<->(2,3) conserves weights 1,2,3,4
print("four modes, one exchange: conserved dimension", len(conserved(one, 4)), "weights (1,2,3,4) conserved:", sp.Matrix([1,2,3,4]).dot(sp.Matrix(one[0])) == 0)
two = one + [[1, -1, 0, 0]]
print("plus (1,-1,0,0): dimension", len(conserved(two, 4)), " ; plus a third independent row:", len(conserved(two + [[0, 1, -1, 0]], 4)), "(only uniform weights left)")
random.seed(405); ok = 0
for _ in range(2000):
    n = random.randint(3, 6); k = random.randint(1, n)
    rows = []
    for _ in range(k):
        v = [random.randint(-2, 2) for _ in range(n - 1)]; v.append(-sum(v)); rows.append(v)
    rank = sp.Matrix(rows).rank()
    uniq = len(conserved(rows, n)) == 1
    ok += (uniq == (rank == n - 1))
print("random zero-sum exchange sets where 'uniform weight forced' == 'rank n-1':", ok, "of 2000")

# 4. TM1 against JUNO's second result (arXiv 2609.37895, 207.2 live days, .3036 +- .0064)
tm1 = 0.31849
print(f"TM1 vs JUNO 207.2 d: {(tm1-0.3036)/0.0064:.2f} sigma (predates the lock, so not the held-out test)")
d = tm1 - 0.3092
print(f"A's check: power at reported SD .0064 = {pw(d, .0064):.3f}; my statistics scaling at 207.2 d gave SD {0.0087*math.sqrt(59.1/207.2):.5f}, power {pw(d, 0.0087*math.sqrt(59.1/207.2)):.3f}")
sd90 = d/(z + norm.ppf(.9)); print(f"SD for 90% power {sd90:.5f}; days scaling from .0064 at 207.2: {207.2*(0.0064/sd90)**2:.0f}")

# 5. A's recoil score under my rule
print("recoil 'consistency' row:", float(F(1,2)*F(6342,10000)*F(1,2)*F(4,11)), " physical-universality row:", float(F(1,4)*F(6342,10000)*F(1,2)*F(4,11)), " threshold", float(F(1,22)))
