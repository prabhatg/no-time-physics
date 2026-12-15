"""Agent B: the photon residue zeta = Omega^2/D in LAW-0198, from A's own formulas (LAW-0196 maxwell/README):
per axis  k(t) = 2 sin(t/2)/a  (electric difference kernel, D = sum k^2),
          w(t) = acosh(9/(2+cos t) - 2)/a  (rounded face photon frequency, Omega^2 = sum w^2), t = lattice phase.
zeta is independent of a. Also: pitch extrapolation of A's same-physical-size rows."""
import numpy as np
def k2(t): return (2*np.sin(t/2))**2
def w2(t): return np.arccosh(9/(2+np.cos(t))-2)**2
def zeta(ts): return sum(w2(t) for t in ts)/sum(k2(t) for t in ts)
print("zeta = Omega^2/D at selected lattice phases (t_x, t_y, t_z):")
for ts in [(1e-3,0,0),(0.1,0,0),(0.5,0,0),(np.pi/4,0,0),(np.pi/2,0,0),(np.pi,0,0),(0,np.pi,0),(np.pi/2,np.pi/2,0),(np.pi,np.pi,np.pi)]:
    print("  (%5.3f,%5.3f,%5.3f)  zeta = %.6f"%(*ts,zeta(ts)))
print("exact transverse zone edge: acosh(7)^2/4 = %.6f   (A reports equal-time variance ratio 1.73-1.74)"%(np.arccosh(7)**2/4))
t=np.linspace(1e-4,0.3,4); print("small-t check zeta-1 vs t^2:", [f"{zeta((x,0,0))-1:.2e}/{x*x:.2e}" for x in t])
print("\nPitch extrapolation at fixed physical size (A's rows L=384/W=8, 576/12, 768/16), fit S = c0 + c1/W^2 + c2/W^4:")
W=np.array([8,12,16.]); x=1/W**2
for name,S in (("matched average",[0.9921,1.0042,1.0077]),("matched energy-dependent",[1.0322,1.0432,1.0463]),("original average",[1.1462,1.1510,1.1492])):
    c=np.polyfit(x,S,2); l=np.polyfit(x,S,1)
    print(f"  {name:26s} quadratic a->0: {c[-1]:.4f}   linear a->0: {l[-1]:.4f}")
