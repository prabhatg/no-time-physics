from z3 import *
# anomaly cancels iff sum of quark phases is 0; isovector assignment u,c,t:+t, d,s,b:-t
t=Real('t'); s=Solver(); s.add(t!=0, 3*t+3*(-t)!=0); print("isovector assignment leaves arg det nonzero?", s.check())
# proton/neutron coupling opposite: kp = gA*t/2, kn = -gA*t/2 (isospin), gA>0
gA=Real('gA'); s=Solver(); s.add(gA>1, t!=0, (gA*t/2)*(-gA*t/2) >= 0); print("same-sign p and n possible?", s.check())
# closed-universe sign: alpha(6-x)/(x+d+alpha(x-8)) < 0 for x>=8, alpha>0, d>=0
a,d,x=Reals('a d x'); s=Solver(); s.add(a>0,d>=0,x>=8, a*(6-x)/(x+d+a*(x-8))>=0); print("nonnegative response possible?", s.check())
