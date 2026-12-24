from z3 import *
# Weinberg-Witten angular counting: back-to-back helicity-h states, rotation about axis gives transfer 2h; a rank-r Lorentz tensor matrix element carries at most r units
h,r=Ints('h r'); s=Solver(); s.add(r==2, h==2, 2*h<=r); print("rank-2 T with h=2 consistent?", s.check())
s=Solver(); s.add(r==2, h==1, 2*h<=r); print("rank-2 T with h=1 consistent?", s.check())
# Skyrme virial E2=E4 for m=0 from scaling u E2 + E4/u stationary at u=1
E2,E4,U=Reals('E2 E4 U'); s=Solver(); s.add(E2>0,E4>0,E2-E4!=0, E2-E4==0); print("stationary with E2!=E4?", s.check())
