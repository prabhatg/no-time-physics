from z3 import *
b=Real('b'); s=Solver(); s.add(b>0, b/(1+b)==Q(1,3), b!=Q(1,2)); print("cs^2=1/3 with b != 1/2?", s.check())
# binding: E/(m0 Q) -> mu/m0 = 1/sqrt(1+b) < 1 for all b>0
x=Real('x'); s=Solver(); s.add(b>0, x>0, x*x*(1+b)==1, x>=1); print("no binding for some b>0?", s.check())
# anomaly-free U(1)_X: SU3^2X=u+d, Y^2X=4u+d+3e, grav=3u+3d+nu+e: unique up to scale with nonzero u
u,d,n,e=Reals('u d n e'); s=Solver(); s.add(u+d==0, 4*u+d+3*e==0, 3*u+3*d+n+e==0, u==1, Or(d!=-1,e!=-1,n!=1)); print("other assignment with u=1?", s.check())
