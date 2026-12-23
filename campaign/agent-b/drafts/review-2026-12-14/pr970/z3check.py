from z3 import *
# support dependence: k_h = k_wall + M z_h ; isolated free fall supported at energy center z_E = -k_wall/M gives 0
k,M,zh=Reals('k M zh'); s=Solver(); s.add(M>0, zh==-k/M, k+M*zh!=0); print("energy-center support with nonzero k_h?", s.check())
# quadrupole (rank-2) tide connects j=1/2 -> 3/2 (triangle |j1-j2|<=2<=j1+j2) but not 1/2 -> 1/2 for rank 2
j1,j2=Reals('j1 j2'); s=Solver(); s.add(j1==Q(1,2), j2==Q(1,2), Abs(j1-j2)<=2, 2<=j1+j2); print("rank-2 tide couples 1/2->1/2?", s.check())
s=Solver(); s.add(j1==Q(1,2), j2==Q(3,2), Abs(j1-j2)<=2, 2<=j1+j2); print("rank-2 tide couples 1/2->3/2?", s.check())
# Delta identification: model mass ratio 1.4649 vs measured 1.3131: differ by >10%
x=Real('x'); s=Solver(); s.add(x==Q(14649,10000)/Q(13131,10000), x<Q(11,10)); print("within 10%?", s.check())
