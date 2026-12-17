from check import *
from z3 import Reals,SolverFor,unsat
d,x,y,c0=Reals('d x y c0')
solver=SolverFor('QF_NRA')
solver.add(d>0,x>0,y>x,c0*(d+x)==d*d,c0*(d+y)==d*d)
assert solver.check()==unsat
print('two-wave cancellation with a common contact unsat')
print('ticks 1e-10 h lambdaSquared m Q massSquaredSlope scaledSlope shiftedAfterQ1Contact energySlope(P=0,5,6,8)')
for h in (r(1),r('.5')):
 d,u,v=band(0,h,r('.5'))
 for l in (r(1),r('.01')):
  A=d*d+l*anti(d,u)+l*l*(anti(d,v)+u*u)
  for m in [r('1.50'),r('1.99')]:
   s=m*m
   if eig(A)[0]<s:continue
   cost=quad(f,(A-s*I).inv(),f)
   C=A-f*star(f)/cost
   t=eig(C)[1]
   delta=t-s
   B=(J*C-C*J)/10
   vec=(A-s*I).inv()*f;vec=vec/quad(vec,I,vec).sqrt()
   assert delta>0
   tiny(quad(vec,B,vec))
   tiny((C-t*I)*B*vec)
   for Q in (r('.25'),r(1),r(4)):
    scalar=-delta*delta/(200*(Q+delta))
    shifted=scalar+delta*delta/(200*(1+delta))
    tiny(scalar+quad(vec,B*(C+(Q-s)*I).inv()*B,vec)/2)
    if Q<1:assert shifted<0
    elif Q>1:assert shifted>0
    else:tiny(shifted)
    vals=[Q*Q*scalar,scalar,Q*Q*shifted]
    for P in [0,5,6,8]:
     p=[(s+P*P).sqrt(),r(0),r(0),r(P)]
     P0=rot(p,h,l)
     rhs=quad(P0*vec,P0*B*(C+(Q-s)*I).inv()*B*star(P0),P0*vec)
     tiny(rhs+2*scalar)
     second=I*0
     for sign in (-1,1):
      p1=p[:];p1[1]=sign*Q.sqrt()
      assert dot(p1,p1).overlaps(s-Q)
      P1=rot(p1,h,l)
      G=P1*(C+(Q-s)*I).inv()*star(P1)
      T=P1*(s*I-C-Q*B)*star(P0)/2
      second-=star(T)*G*T
     x=quad(P0*vec,second,P0*vec)
     tiny(x-scalar*Q*Q)
     vals.append(x/(2*p[0]))
    print(float(h),float(l),float(m),float(Q),*map(tick0,vals))
