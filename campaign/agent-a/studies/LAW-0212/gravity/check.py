from z3 import *
x,y,a,b,c,d,t,u,z,q,r,e=Reals("x y a b c d t u z q r e")
def prove(label,*conds):
 s=SolverFor("QF_NRA")
 s.add(*conds)
 print(label,s.check())
 assert s.check()==unsat
prove("affine constraints",a*d-b*c!=0,x*(a*d-b*c)==t*d-u*b,y*(a*d-b*c)==t*c-u*a,Or(x*a-y*b!=t,x*c-y*d!=u))
prove("positive charge",e>0,z>r,q*e==z-r,q<=0)
prove("paired monotonicity",a>0,b>a,t>0,a*a*(t+b)*(t+4*b)>=b*b*(t+a)*(t+4*a))
prove("affine filter convex",a>=0,b>=0,a<=1,b<=1,x>=0,x<=1,y==(1-x)*a+x*b,Or(y<0,y>1))
