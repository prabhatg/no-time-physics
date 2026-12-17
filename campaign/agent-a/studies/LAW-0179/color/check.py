from z3 import Solver,Reals,sat,unsat
d,c,b,i,v,j,h,a=Reals('d c b i v j h a')
def test(label,expected,*args):
    s=Solver()
    s.add(*args)
    assert s.check()==expected
    print(label,expected)
base=[d>0,2*d*c==1,8*b==c,2*i==c,i*v*v==b,v>=0]
test('common speed',unsat,*base,v!=1/2)
test('IR Courant',unsat,*base,v*v*3>=1)
test('leapfrog UV',unsat,h==4,a==1-h*h/2,a>=-1)
test('flat band mismatch',unsat,*base,j==0,v==j)
test('hopping repair',sat,*base,d==3,j==.25,2*j==v)
test('adjoint weight',unsat,0<h,h<1/32,1-6/8-8*h<=0)
test('adjoint rival',sat,h==1/64,a==h/8,a!=0)
