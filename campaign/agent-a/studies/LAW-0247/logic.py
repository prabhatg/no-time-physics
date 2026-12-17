from z3 import Reals,Or,SolverFor,sat,unsat,RealVal as Q
def test(name,target,*conds):
    s=SolverFor('QF_NRA')
    s.add(*conds)
    answer=s.check()
    print(name,answer)
    assert answer==target
x,y,t,k,q,a,b,d,h,F,u,w,g,z=Reals('x y t k q a b d h F u w g z')
test('cold_escape',unsat,t>0,t*t==1+y,k>0,k<=Q('3e-8'),a<Q('1e-6'),
 (y-a)**2*t*t+(x-b)**2<=Q('1.1')*k*k*t**3,Or((y-a)**2>(1.05*k)**2,(x-b)**2>(1.05*k)**2))
test('contrast_overlap',unsat,x-1.46*y<=.004,u-1.46*w>=.021,(x-u)**2<=Q('.0069')**2,(y-w)**2<=Q('.0069')**2)
test('common_pressure',unsat,q>=-1,q<=1,a-b<=.004,a+b<=.004,a+b*q>=.021)
test('widened_coefficient',sat,q>=-1,q<=1,a-.5*b<=.004,a+.5*b<=.004,a+b*q>=.021)
test('entropy_loss',unsat,h>0,t>0,b>0,q>=0,g>=0,3*t*z==4*b-F,t*u==g*q-h*(4*b-F),u+3*h*z<0)
test('stop_after_exit',sat,b>0,g>0,q>0,g*q>h*(4*b-F),h>0,F>0,F<b)
test('range_line_independent_rank',unsat,x>0,y>0,x*y==1,a*x==1,x*b==-y,a*y+b!=0)
