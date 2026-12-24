from z3 import *
# tree D-wave: a20 + 2 a22 = 0 vs data 17.8 + 2*1.85 = 21.5 (x1e-4) with sigma ~0.66: more than 5 sigma
x=Real('x'); s=Solver(); s.add(x==Q(215,10)/Q(66,100), x<5); print("tree relation within 5 sigma of data?", s.check())
# five massless polarizations cannot be reduced by finite b: count stays 5 for any finite b
b=Real('b'); c=Real('c'); s=Solver(); s.add(c>0, b>-3*c*c/2, Or(c*c+b/2<=0, c*c+2*b/3<=0)); print("finite stable b removing a polarization (speed^2<=0)?", s.check())
# critical coupling: g<2 no zero mode, g=2 zero mode (quadratic form int s(f-2m)^2 + (2-g)m^2)
g,m=Reals('g m'); s=Solver(); s.add(g<2, m!=0, (2-g)*m*m<=0); print("zero mode for g<2?", s.check())
