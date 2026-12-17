import sympy as S
import z3 as Z
u,v,c,z,w=S.symbols('u v c z w',positive=True)
X=c*(u**3+v**3-2)
D=(X+6*c-3*c*(z*u**3+w*v**3))/2
def grad(y,l):
    G=y*y*l*(3-(4*X-2*D/l)/(3*y))+c*y**4*(4*l-1)
    return 3*G/(y*c*u**3)
t=(v/u)**3
b=1/(c*u**2)
e=4/u**3
K=u**2*(3+2*D/u)/z+3*c*u**4
assert S.cancel(grad(u,z)-(t-2+e+(5-4*t+9*b+2*e)*z-3*t*w))==0
assert S.cancel(grad(v,w)-(1-2*t+e+(5*t-4+9*v/u*b+2*e)*w-3*z))==0
assert S.cancel(K*z/(c*u**4)-(1+t+e+3*b-3*t*w))==0
print('normalized diagonal identities verified')
def test(name,*conds):
    s=Z.SolverFor('QF_NRA')
    s.add(*conds)
    status=s.check()
    print(name,status)
    assert status==Z.unsat
u,c,t,z,w,e,b,T=Z.Reals('u c t z w e b T')
test('large scale error',u>=50,c>.0088,b*c*u**2==1,e*u**3==4,Z.Or(9*b+2*e>=.41,e>=.001,e+3*b>=.14))
box=[t>0,t<=1,z>0,w>0]
test('left gradient',*box,(5.41-4*t)*z>1.999-t+3*t*w,z<=.36)
test('right gradient and kinetic',*box,3*t*w<1.14+t,3*z<1.001-2*t+(5*t-3.59)*w,z>.36)
test('trace consequence',u>0,u<50,c>0,c<.009,2*(T-12)<15*c*u,T>=15.375)
