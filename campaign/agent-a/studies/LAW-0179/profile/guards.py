from z3 import SolverFor,Real,Reals,Q,Or,unsat,sat
def test(tag,target,*hyp):
    s=SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*hyp)
    result=s.check()
    print(tag,result)
    assert result==target
x,y,z,p=Reals('x y z p')
p=Q(4,5)
a=(1/p)**3/705600
b=(Q(1,2100)-2*x**3*(p**2+p))/p**2
c=(Q(1,20)-3*x*x*(p+1)-y*y*(2*p+1))/p
# Isolate positive roots in sequence. Bounds widened outwards.
X=[40788<x*1000000,x*1000000<40790]
Y=[75970<y*1000000,y*1000000<75990]
Z=[180<z*1000,z*1000<181]
test('x',unsat,Or(Q(40788,1000000)**4>=a,Q(40790,1000000)**4<=a))
test('y',unsat,*X,Or(Q(75970,1000000)**3>=b,Q(75990,1000000)**3<=b))
test('z',unsat,*X,*Y,Or(Q(180,1000)**2>=c,Q(181,1000)**2<=c))
test('isolates',unsat,*X,*Y,*Z,4*x+3*y+2*z>=1)
m4,m3,m2=Reals('m4 m3 m2')
test('moments',unsat,m4==a,m3==b,m2==c,Or(
    24*m4*p**3!=Q(1,29400),
    6*(2*x**3*(p**2+p)+m3*p**2)!=Q(1,350),
    2*(3*x**2*(p+1)+y**2*(2*p+1)+m2*p)!=Q(1,10)))
u,v,prob=Reals('u v prob')
test('biased',unsat,u>=0,u<=1,v>=0,v<=1,prob==Q(3,5)+(u+v)/5,Or(prob<0,prob>1))
test('extra correlation',sat,prob==p*p+Q(1,300),prob>p*p)
