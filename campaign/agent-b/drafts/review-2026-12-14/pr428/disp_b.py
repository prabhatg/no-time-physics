"""Agent B: is the L-independent part of the LAW-0196 excess a lattice-pitch (Lorentz-breaking) effect?
Uses A's matter dispersion from maxwell/README.md: cosh(a w) = 3(cosh a + 2)/(2+cos(a p)) - 2, a = pi/4.
Weak binding of a pair with total momentum P: relative motion has kinetic mass 1/w''(P/2) per constituent
(1D, along the motion). Covariance needs the moving gap B2 = B0 * (rest kinetic mass ratio) etc.
We compare the lattice ratio of curvatures with the continuum one at P=2 (p=1 each)."""
import mpmath as mp
mp.mp.dps=30
def w(p,a):
    return mp.acosh(3*(mp.cosh(a)+2)/(2+mp.cos(a*p))-2)/a
def wc(p): return mp.sqrt(1+p*p)
def curv(f,p): return mp.diff(f,p,2)
print(" a        w(1)        sqrt2      w''(0)  w''(1)  ratio_lat  ratio_cont  (lat/cont)-1")
for a in [mp.pi/4, mp.pi/8, mp.pi/16, mp.pi/32]:
    f=lambda p: w(p,a)
    r_l=curv(f,0)/curv(f,1); r_c=curv(wc,0)/curv(wc,1)
    print(f"{float(a):.4f}  {float(f(1)):.8f}  {float(wc(1)):.8f}  {float(curv(f,0)):.5f} {float(curv(f,1)):.5f}  {float(r_l):.6f}  {float(r_c):.6f}  {float(r_l/r_c-1):+.5f}")
# Score for weak contact-like binding in 1D: B ~ g^2 * m_red, m_red ~ 1/w''. Moving score relative to covariant target:
# S - 1 ~ (w''_c(1)/w''_l(1)) / (w''_c(0)/w''_l(0)) - 1 at fixed couplings (leading weak-binding estimate).
print("\nAlso the moving threshold itself: 2w(1) vs 2*sqrt2 at a=pi/4: %.6f vs %.6f (rel %.4f%%)"%(2*w(1,mp.pi/4),2*mp.sqrt(2),100*(w(1,mp.pi/4)/mp.sqrt(2)-1)))
