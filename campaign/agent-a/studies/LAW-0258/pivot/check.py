from flint import arb as A,ctx
from z3 import Reals,SolverFor,sat,unsat
def test(name,exp,*q):
    s=SolverFor('QF_NRA')
    s.add(*q)
    assert s.check()==exp
    print(name,exp)
x,y,z,w,k,c=Reals('x y z w k c')
test('odd',unsat,x==-x,x!=0)
test('pivot',unsat,z==0,c>0,3*c*z*z!=c*z*z)
test('circle',sat,x!=0,y!=0,x*x+y*y==1)
test('singular',unsat,x==0,y!=0,y==x*z)
test('torque',unsat,y>0,x*k*y-y*(1+k*x)>=0)
test('respond',sat,x>0,y>0,z>0,z*z*y*y>x)
test('cold_limit',unsat,x>0,y>=0,c>0,c<1,y<=c*(x+y),(1-c)*y>c*x)
test('absent',sat,y>0,x>0,z==0,z*z*y*y<x)
for ctx.prec in (128,192):
    print('bits',ctx.prec)
    def emit(t,*v): print(t,*[a.str(11) for a in v])
    s=A('2.61716e-6')*A('1 +/- .01')
    p=A('2.1e-9')*A('1 +/- .01')
    b=A('.031')
    T=(b*p/(1-b)).sqrt()/s
    emit('Tcrit endpoints, scale invariant benchmark',T.lower(),T.upper(),A('1.1e-10').sqrt()/s)
    assert T>3 and T<3.3
    for t in [0,1,3,4,10]:
        r=(t*s)**2
        f=r/(p+r)
        emit('T='+str(t),r,f.lower(),f.upper())
        assert (f<b if t<4 else f>b)
    for a in ('.1','.5','1'):
        u=A(a)/2
        t=u.cos()/u.sin()
        emit('angle '+a+' full transfer, fCDM ceiling',t,T/t)
    emit('mass square over H square at pivot',-3*A('.0174897780892'))
    data=[r.split() for r in open('modes.log') if r.startswith('summary')]
    assert len(data)==4 and all(A(r[-4])>s.lower() and A(r[-4])<s.upper() for r in data)
