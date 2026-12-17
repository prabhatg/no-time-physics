import z3 as z
def test(name,*args,expected=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*args)
    r=s.check()
    assert r==expected
    print(name,r)
S,G,D,C,x,y,T,P,A,E,h,u,v,a,b=z.Reals('S G D C x y T P A E h u v a b')
test('causal sound',S>0,G>=0,C==3*S+G,x*C==S,z.Or(x<=0,x>z.Q(1,3)))
test('trace pressure shift',T>0,E==T*x-P,E-3*P!=T*x-4*P)
test('equal endpoint energy and entropy',T>0,P==0,x==0,E==T*x-P,E!=0)
test('thermal profile freedom',T>0,P!=0,x>0,E==T*x-P,E-3*P!=0,expected=z.sat)
test('homogeneous initial freedom',x>0,h>0,x==a*a+b*b,a!=0,b!=0,expected=z.sat)
test('adiabatic driving term',x==G/2-2*h*h,y==x*u+h*h*v,-y-3*h*h*u!= -h*h*(u+v)-G*u/2)
test('adjoint residual',x==b,y==3*h*b-a,x*P+a*(E-h*u)+y*E+b*(-P-3*h*E)!=-a*h*u)
