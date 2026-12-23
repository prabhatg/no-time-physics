from z3 import *
q,y,b=Reals('q y b'); s=Solver()
s.add(q< -1, y<1, b>=0, b<1, (1+q)*b-q-y <= 0)  # bracket (1+q)b^2-q-y <=0 ?
print("radial accel bracket >0 for all timelike speeds when q<-1,y<1:", s.check())
s=Solver(); x1,x2,x3,p1,p2,p3=Reals('x1 x2 x3 p1 p2 p3')
# diagonal: cost sum x_i/p_i >= (sum sqrt x)^2 ; use r_i^2=x_i
r1,r2,r3=Reals('r1 r2 r3')
s.add(r1>0,r2>0,r3>0,p1>0,p2>0,p3>0,p1+p2+p3==1, r1*r1/p1+r2*r2/p2+r3*r3/p3 < (r1+r2+r3)**2)
print("Cauchy-Schwarz allocation bound violated?:", s.check())
