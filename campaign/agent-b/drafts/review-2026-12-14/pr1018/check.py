# B: LAW-0479 two-mode mass matrix and the spin-force relation
from math import sqrt
phi=(1+sqrt(5))/2
lo,hi=(3-sqrt(5))/2,(3+sqrt(5))/2          # eigenvalues of [[1,-1],[-1,2]] in units of m0^2
print("mass ratio heavy/light", sqrt(hi/lo), "phi^2", phi**2, "A's 13.308/5.083 =", 13.308/5.083)
print("range ratio 38.82/14.83 =", 38.82/14.83)
hc=1.973269804e-7
print("ranges from masses (um):", hc/5.083e-3*1e6, hc/13.308e-3*1e6)
# For any two planar Yukawa modes with ranges l1,l2, Y = y1 e^{-z/l1} + y2 e^{-z/l2} and
# A = a1 e^{-z/l1} + a2 e^{-z/l2} obey A = (Y - L0^2 Y'')/R (k=0) iff a_i = y_i (1 - L0^2/l_i^2)/R.
# Opposite-sign residues in Y with the same sign in A is what the relation encodes.
l1,l2=hc/5.083e-3*1e6, hc/13.308e-3*1e6
L0=23.9923
f1,f2=1-L0**2/l1**2, 1-L0**2/l2**2
print("factor per mode (1 - L0^2/l^2):", f1, f2, "-> signs", "same" if f1*f2>0 else "opposite")
print("L0^2 vs l1*l2:", L0**2, l1*l2)
