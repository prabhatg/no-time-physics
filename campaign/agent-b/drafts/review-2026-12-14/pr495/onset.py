# Agent B new result for LAW-0231: the graph distance between metric sites is the onset exponent of the
# retarded cross response. For (Pi d_t^2 + k^2 Pi + L) h = source, G(t) = sin(sqrt(W) t)/sqrt(W) Pi^-1 with W = k^2 + Pi^-1 L,
# and (Pi^-1 L)^n has zero (i,j) entry for n < graph distance l, so G_ij ~ c t^(2l+1), c = |(Pi^-1 L)^l_ij|/((2l+1)! pi_j).
import sympy as sp
from mpmath import mp, mpf, sqrt, sin, quad, log, pi as PI
mp.dps = 30
print("== 1. Three-site tree: exact Taylor series of the retarded responses ==")
tt, k2, s, r = sp.symbols('t k2 s r', positive=True)
p = (1-r)/2; T = s/r
A, B = T/(T-s), s/(T-s)
w = lambda m: sp.sqrt(k2+m)
Gx = sp.sin(w(0)*tt)/w(0) - A*sp.sin(w(s)*tt)/w(s) + B*sp.sin(w(T)*tt)/w(T)
Gs = sp.sin(w(0)*tt)/w(0) + A*sp.sin(w(s)*tt)/w(s) + B*sp.sin(w(T)*tt)/w(T)
print(" cross:", sp.simplify(sp.series(Gx, tt, 0, 7).removeO()))
print(" same leaf:", sp.simplify(sp.series(Gs, tt, 0, 3).removeO()))
print(" so cross ~ s t * t^5/120 (k-independent), same leaf ~ (1+A+B) t; a single shared metric gives exponent 1.")
print("== 2. Generic four-site path: leading exponents 1, 3, 5, 7 ==")
pis = [sp.Rational(1,5), sp.Rational(3,10), sp.Rational(1,4), sp.Rational(1,4)]
m = [2, 3, 5]
L = sp.zeros(4)
for i, mi in enumerate(m):
    L[i,i] += mi; L[i+1,i+1] += mi; L[i,i+1] -= mi; L[i+1,i] -= mi
Pinv = sp.diag(*[1/x for x in pis]); W = Pinv*L
for j in range(4):
    for n in range(4):
        if (W**n)[0, j] != 0:
            print(f"  site 0 -> site {j}: first nonzero power n={n}, exponent {2*n+1}, coefficient {(-1)**n*(W**n)[0,j]/sp.factorial(2*n+1)/pis[j]}")
            break
print("== 3. Drive-independence: sin^4 pulse (parent), k=.5, LAW-0230 fit ==")
sv = mpf('13.1779289617'); pv = mpf('0.0086543123993'); rv = 1-2*pv; tv = sv/rv
Av, Bv = tv/(tv-sv), sv/(tv-sv); kk = mpf('0.25')
g = lambda m, x: sin(sqrt(kk+m)*x)/sqrt(kk+m)
Gxn = lambda x: g(0, x) - Av*g(sv, x) + Bv*g(tv, x)
Gsn = lambda x: g(0, x) + Av*g(sv, x) + Bv*g(tv, x)
f = lambda u: sin(PI*u/2)**4
resp = lambda G, x: quad(lambda u: f(u)*G(x-u), [0, x])
prev = None
for x in (mpf('0.02'), mpf('0.04'), mpf('0.08'), mpf('0.16')):
    rx, rs = resp(Gxn, x), resp(Gsn, x)
    ratio = rx/rs
    slope = (log(ratio)-log(prev))/log(2) if prev else None
    print(f"  t={float(x):5.2f}: cross {float(rx):.4e}  same {float(rs):.4e}  ratio {float(ratio):.4e}  log-slope {float(slope) if slope else '-'}")
    prev = ratio
print("  Expected ratio slope 2l = 4: the drive's own onset (t^4 here) cancels in the ratio.")
