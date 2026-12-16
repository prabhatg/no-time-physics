# Agent B: drop only the UV condition w_inf >= 0 of the LAW-0226 positive-spectrum argument.
# A(Q)/B = w_inf + sum_i w_i s_i/(s_i+Q) = 1 - sum_i w_i Q/(s_i+Q), w_i >= 0 (w_inf = 1 - sum w_i free).
# Paired response p(k) = sum_i w_i 12Q^2/((s_i+Q)(s_i+4Q)), Q = k^2.
# Question: how far up in Q can A stay positive while both targets hold?
import numpy as np
from scipy.optimize import linprog
p5, p25 = 0.44392331348164, 0.02969309008393
def K(s, Q): return 12*Q*Q/((s+Q)*(s+4*Q))
s = np.logspace(-4, 5, 3001)
def solve(tol, qmax=None, objective="T"):
    k1, k2 = K(s, .25), K(s, 1/16)
    rows, b = [k1, -k1, k2, -k2], [p5*(1+tol), -p5*(1-tol), p25*(1+tol), -p25*(1-tol)]
    if qmax is not None:
        for Q in np.linspace(qmax/200, qmax, 200):   # A(Q) >= 0  <=>  sum w Q/(s+Q) <= 1
            rows.append(Q/(s+Q)); b.append(1.0)
    return linprog(np.ones_like(s), A_ub=np.vstack(rows), b_ub=b, bounds=(0, None), method="highs")
for tol in (1e-9, 0.01):
    r = solve(tol); w = r.x; T = w.sum(); i = np.argmax(w)
    print(f"tol {tol}: least finite spectral weight T = {T:.4f}; so w_inf <= {1-T:.4f}; dominant atom s = {s[i]:.4g}")
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo+hi)/2
        if solve(tol, mid).status == 0: lo = mid
        else: hi = mid
    print(f"   largest Q with A(Q) >= 0 on [0,Q] still feasible: Q = {lo:.5f}  (k = {lo**0.5:.5f}); probe momenta k = .25 and .5")
# single-atom closed form
rr = p25/p5; s1 = (1-rr)/(16*rr-1); w1 = p5/K(s1, .25)
print(f"single atom: s = {s1:.6f}, weight {w1:.4f}, A zero at Q = {s1/(w1-1):.6f}, k = {(s1/(w1-1))**0.5:.6f}")
