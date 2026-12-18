# Agent B checks for LAW-0303/0304 (#645, #646). numpy/mpmath/sympy. Exact where stated, else numerical.
import numpy as np, mpmath as mp, sympy as sp
print("== 1. Four-event counterexample (exact where symbolic)")
A = sp.Matrix([[1,1],[1,0]])
sv = sorted([sp.sqrt(e) for e in (A.T*A).eigenvals()], key=lambda v: float(v), reverse=True)
print(" singular values:", [sp.nsimplify(sp.simplify(v)) for v in sv], " phi =", float((1+sp.sqrt(5))/2))
# Q = i [[0,-A],[A^T,0]] on (b1,b2,t1,t2); W = positive part
Ad = np.array([[1.,1.],[1.,0.]]); Z = np.zeros((2,2))
Q = 1j*np.block([[Z, -Ad],[Ad.T, Z]])
w, V = np.linalg.eigh(Q)
W = sum(w[k]*np.outer(V[:,k], V[:,k].conj()) for k in range(4) if w[k] > 0)
print(" ||W - W^T - Q|| =", np.abs(W - W.T - Q).max())
def sj_entropy(W, Q, idx):
    Ws, Qs = W[np.ix_(idx,idx)], Q[np.ix_(idx,idx)]
    lam = np.linalg.eigvals(np.linalg.solve(Qs, Ws))
    lam = lam[np.abs(lam) > 1e-12]
    return float(np.real(sum(l*np.log(abs(l)) for l in lam if abs(l-1) > 1e-12)))
# A's rows are minima b1,b2 (indices 0,1) to maxima t1,t2 (2,3); the pair (b1,t1) = (0,2)
print(" S(b1,t1) uncut =", round(sj_entropy(W, Q, [0,2]), 6), " (A: 0.486508)")
k = np.argmax(w); Wc = w[k]*np.outer(V[:,k], V[:,k].conj()); kn = np.argmin(w)
Qc = Wc - Wc.T
print(" largest pair only: spacelike (b2,t2) commutator entry", np.round(Qc[1,3], 6), " 1/sqrt5 =", round(1/np.sqrt(5), 6))
print(" truncated block A' =", np.round(np.imag(Qc[2:,:2]).T, 6))
try: print(" S(b1,t1) truncated =", round(sj_entropy(Wc, Qc, [0,2]), 6), " (A: 0)")
except np.linalg.LinAlgError: print(" truncated restricted Q singular -> generalized problem degenerate (entropy taken as 0)")

print("== 2. Two-reading monotonicity bound, signed kernel (direct Bessel quadrature)")
mp.mp.dps = 20
a = mp.pi/24; D = mp.sqrt(6)/4; c = mp.sqrt(6)/(2*mp.pi); U = mp.mpf('0.344043410837')
def x1(w):
    rw = mp.sqrt(mp.mpf(w))
    return 2/mp.sqrt(6*w)*mp.quad(lambda t: t**2*mp.besselk(1, t*rw)*mp.exp(-a*t**4)*(3-4*a*t**4), [0,.5,1,1.5,2,3,4,6])
x, b = x1(mp.mpf(1)/4), x1(1)
print(" X(1/4) =", mp.nstr(x,10), " X(1) =", mp.nstr(b,10))
print(" lower H(1/4) >= x/4 (1 + 2cU/(2+Ux)) =", mp.nstr(x/4*(1+2*c*U/(2+U*x)),9), " (A: > 1.1291793)")
print(" upper H(1) <= b(1+cU) =", mp.nstr(b*(1+c*U),9), " (A: < 1.0868641)")
for r in [1, 1.7, 4, 16]:
    R = mp.mpf(r)**2; H = lambda y, X: y*(X + c*R*mp.log(1+U*X/R))
    print(f"  r={r}: H(1/4)={mp.nstr(H(mp.mpf(1)/4,x),8)}  H(1)={mp.nstr(H(1,b),8)}")

print("== 3. Entropy scaling arithmetic (A's summary numbers, r=4, a=.70)")
S = {128: .1563, 512: .3594, 2048: .6770}
for name, p in [("area R^2", .5), ("spatial volume R^3", .75), ("spacetime volume R^4", 1.0)]:
    pred = S[512]*4**p
    print(f" {name}: forecast {pred:.4f} vs {S[2048]}: overshoot {100*(pred/S[2048]-1):.2f}%")
print(" local exponent of S in R (S ~ R^n, R ~ M^(1/4)):", round(4*np.log(S[512]/S[128])/np.log(4), 3), round(4*np.log(S[2048]/S[512])/np.log(4), 3))
for eta in [.003516, .010138, .011241]:
    print(f" eta l^2 = {eta}: G/l^2 = 1/(4 eta) = {1/(4*eta):.2f};  scalar-like species needed for G = l^2: {1/(4*eta):.0f}")
