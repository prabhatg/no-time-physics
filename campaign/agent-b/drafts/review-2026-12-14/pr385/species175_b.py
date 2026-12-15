"""Agent B check of LAW-0175 coverage.md: six (g,h) spectra with equal induced W, and a second and
third gravitational coefficient that tell them apart.
W (LAW-0173 convention, minimal scalars): N_real + N_Weyl - 4 N_vector.
Standard one-loop trace-anomaly coefficients (Duff; Birrell-Davies), per field:
  c (Weyl^2):  real scalar 1/120, Weyl fermion 1/40, vector 1/10
  a (Euler):   real scalar 1/360, Weyl fermion 11/720, vector 31/180
  R^2 term (non-conformal scalars only): (xi-1/6)^2/2 per real scalar -> 1/72 at xi=0.
SM: 4 real Higgs scalars, 15 Weyl per generation, 12 vectors.
Neutral chiral multiplet (LAW-0175): 1 Weyl + 2 real minimal scalars."""
from fractions import Fraction as F
from math import pi
rows=[]
for g,h in [(3,25),(4,20),(5,15),(6,10),(7,5),(8,0)]:
    Ns, Nw, Nv = 4+2*h, 15*g+h, 12
    W = Ns+Nw-4*Nv
    c = F(Ns,120)+F(Nw,40)+F(Nv,10)
    a = F(Ns,360)+F(11*Nw,720)+F(31*Nv,180)
    r2 = F(Ns,72)
    b0 = F(33-4*g,3)
    rows.append((g,h,W,float(c),float(a),float(r2),float(b0)))
print("target W = 24 pi =", round(24*pi,5))
print(" g  h   W     c(W^2)   a(Euler)  R^2(xi=0)  QCD b0")
for x in rows: print(f"{x[0]:2d} {x[1]:2d} {x[2]:4d}  {x[3]:8.4f}  {x[4]:8.4f}  {x[5]:8.4f}  {x[6]:7.3f}")
cs=[x[3] for x in rows]; As=[x[4] for x in rows]
print("c spread across the six: %.4f to %.4f (all distinct: %s)"%(min(cs),max(cs),len(set(cs))==6))
print("a spread across the six: %.4f to %.4f (all distinct: %s)"%(min(As),max(As),len(set(As))==6))
# general degeneracy: any neutral content with n_s real scalars + n_w Weyl, n_s+n_w = 75, keeps W=76 at g=3
print("\nAt g=3 any hidden neutral mix with n_s + n_w = 75 keeps W = 76; c then ranges")
lo = F(4+75,120)+F(45,40)+F(12,10); hi = F(4,120)+F(45+75,40)+F(12,10)
print(f"  all scalars c = {float(lo):.4f}   all Weyl c = {float(hi):.4f}")
print("\nData already removes g>=4 chiral generations (light-neutrino count from the Z width,")
print("and Higgs production via heavy-quark loops); only (3,25) of the six survives.")
