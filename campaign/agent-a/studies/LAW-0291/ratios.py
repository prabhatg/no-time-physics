"""Conditional rational checks on reported decimal inputs, not a rerun of field integrations."""
from fractions import Fraction as Q
# LAW-0211/gravity/README.md. p_c scales as n^(1/4).
mult=(Q('.118')/Q('.13195553'))**4
assert mult<Q('0.63947')
print("Five-group rate multiplier must be below",float(mult))
# LAW-0213/gates.md and LAW-0214/calibration.md. Use conservative input envelopes.
D=Q('.15678529349682')/Q('.065203837921548')
R=Q('.0868185')/Q('.0345132')
r=Q('.08681')/Q('.03452')
d=Q('2.405')
assert R>r>d>D
# If x is order/gravity at the first crossing, it is xD/R at the second.
# Equate x - 1 = 1 - xD/R. Outside that balance one error must grow.
x=2*R/(R+D)
assert x-1==1-x*D/R==(R-D)/(R+D)
assert x-1>(r-d)/(r+d)>Q('.0223')
print("91-group shape ratios",float(R),float(D))
print("Best error on displayed values",float(x-1),"lower with rounded inputs",float((r-d)/(r+d)))
