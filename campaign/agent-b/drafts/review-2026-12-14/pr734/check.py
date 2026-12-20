from fractions import Fraction as Fr
import numpy as np
print("== 1. SU(3) quadratic Casimirs C2(b,c) = (b^2+bc+c^2+3b+3c)/3 and ratios to the triplet")
C2=lambda b,c: Fr(b*b+b*c+c*c+3*b+3*c,3)
for name,(b,c) in [("triplet",(1,0)),("sextet",(2,0)),("octet",(1,1)),("decuplet",(3,0))]:
    print(" %-9s C2 = %s, ratio = %s"%(name,C2(b,c),C2(b,c)/C2(1,0)))
print(" A's flux model gives sextet/triplet = 2; Casimir scaling (exact in 2D Yang-Mills) gives 5/2")
print("== 2. Why the whole-action variation sees the future: toy action S = phi^T R phi with strictly retarded R")
rng=np.random.default_rng(346)
n=12; R=np.tril(rng.normal(size=(n,n)),-1); phi=rng.normal(size=n)
grad=(R+R.T)@phi; z=4
phi2=phi.copy(); phi2[8:]+=rng.normal(size=n-8)   # change only the future of z
grad2=(R+R.T)@phi2
print(" in-out gradient at z changes when only the future changes: %.4f -> %.4f"%(grad[z],grad2[z]))
print(" retarded (in-in) response at z, (2R phi)_z: %.4f -> %.4f (unchanged)"%((2*R@phi)[z],(2*R@phi2)[z]))
print(" the Schwinger-Keldysh (closed-time-path) variation replaces R + R^T by the retarded combination")
