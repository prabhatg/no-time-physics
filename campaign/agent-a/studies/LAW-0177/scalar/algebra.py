from z3 import Reals, SolverFor, Or, sat, unsat, get_version_string
print('z3',get_version_string())
def test(label,prediction,*facts):
    s=SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*facts)
    result=s.check()
    print(label,result)
    assert result == prediction
    if result==sat: print(s.model())
x,y,a,b,u,v=Reals("x y a b u v")
def h(x,a,b):
    return 2*a+4*x*x*b
total=h(x,a,b)*h(y,u,v)+h(y,a,b)*h(x,u,v)-32*x*x*y*y*b*v
test('hessian',unsat, total!=8*(a*u+(x*x+y*y)*(a*v+b*u)))
test('silent pole numerator',unsat,x*x+y*y>0,x**3-3*x*y*y==0,3*x*x*y-y**3==0)
test('double zero null',sat,x==0,y==0,x**3-3*x*y*y==0,3*x*x*y-y**3==0)
# A zero in a polynomial numerator after clearing denominators
test('axial cancellation',unsat,a!=0,-2*a*b*u-3*a**3+2*a*b*u+2*a**3==0)
