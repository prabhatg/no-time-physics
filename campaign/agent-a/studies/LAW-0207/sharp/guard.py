from z3 import *
t,u,v,x,d,w=Reals("t u v x d w")
def no(*args):
 s=SolverFor('QF_NRA');s.add(*args)
 assert s.check()==unsat
no(w>0,16*w<=17,1600*d>=6435,340*d<1287*w)
no(w>0,340*d>=1287*w,1000*(4*w-d)>54*4*w)
no(t>=.25,u>=.25,v>0,(v-t-u)**2-4*t*u < v*(v-2*t-2*u))
no(t>=.25,u>=.25,t<=.5,u<=.5,(t+u-.5)<0)
print("budget, average and phase algebra unsat")
from fractions import Fraction as F
B=RealVal('.29');K=RealVal('4.7');W=RealVal('1.0625')
a=RealVal('2.2201')
C=4*B**3/(27*K*K)
g=B*(4-1/a)-C
d0=4*W-RealVal('4.021875')
H0=B*d0/g
H,X=Reals('H X')
L=W-H
no(x>=0,K*x**3<B*x*x-C)
no(X>=0,H>=0,H<=d0/2,t>=0,t>=g*(H-H0)+B*X,
   L**2-2*W*X/5+2*L*t<(W-H0)**2)
print('cubic envelope and integrated minimization unsat')
