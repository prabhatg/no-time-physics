from z3 import *
# sigma is an axial vector (P:+1 relative sign of vector components flip? use transformation of the dot product)
# Under P: sigma -> sigma, g -> -g  => sigma.g -> -sigma.g ; under T: sigma -> -sigma, g -> g => -sigma.g
k=Real('k'); s=Solver()
# invariance under P requires k*(+1)*(-1) == k ; under T requires k*(-1)*(+1) == k
s.add(Or(-k==k), k!=0); print("P-invariant nonzero k possible?", s.check())
s=Solver(); s.add(-k==k, k!=0); print("T-invariant nonzero k possible?", s.check())
# annual d_n: amplitude >= 3.5 sigma of a 1.1e-26 single-point error? (just records ratio)
x=Real('x'); s=Solver(); s.add(x==3.96/1.1, x<3.5); print("ratio below 3.5?", s.check())
