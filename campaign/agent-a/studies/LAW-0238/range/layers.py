"""Prospective layered slab contrast using calibration and measured-gap stress tests."""
import numpy as np
import sympy as sy
import z3
A,B,x,y=sy.symbols('A B x y')
assert sy.expand((A+B)*(A*x*x+B*y*y)-(A*x+B*y)**2-A*B*(x-y)**2)==0
print('two-mode Hankel identity exact')
A,B,x,y,g0,g1,g2=z3.Reals('A B x y g0 g1 g2')
def test(name,expected,*terms):
    q=z3.SolverFor('QF_NRA')
    q.add(*terms)
    result=q.check()
    print(name,result)
    assert result==expected
test('strict pair',z3.unsat,A>0,B>0,x>y,A*B*(x-y)**2<=0)
test('single after common gain and offset in gap',z3.unsat,g0==A,g1==A*x,g2==A*x*x,g0*g2!=g1*g1)
test('single plus constant background',z3.sat,A==1,B==1,x==1/2,g0==A+B,g1==A*x+B,g2==A*x*x+B,g0*g2>g1*g1)
test('log-convexity cannot count poles',z3.sat,A==1,B==1,x==.5,y==.4,
     g0==A+B,g1==A*x+B*y,g2==A*x*x+B*y*y,
     g0==2, g1*80==7+6*9+11,
     g2*1600==7**2+6*9**2+11**2)
p=.0086543123993
r=1-2*p
m=20
alpha=2*np.array([1,r])/(3*p)
lam=197.3269804593025*np.array([1,np.sqrt(r)])/m
thickness,receiver=20,50
drho,rd=1.5e4,1.9e4
P=2*np.pi*6.67430e-11*rd*drho*alpha*(lam*1e-6)**2*(-np.expm1(-thickness/lam))**2*(-np.expm1(-receiver/lam))
for step in [10,20]:
    gaps=20+step*np.arange(4)
    F=np.exp(-gaps[:,None]/lam)@P
    H=np.log(F[0]*F[2]/F[1]**2)
    U=F[:-1]-F[1:]
    H4=np.log(U[0]*U[2]/U[1]**2)
    print('step um',step,'pressure Pa',*(f'{v:.9g}' for v in F))
    print('log contrast, inferred held-out fractional gap, common fractional error 3sigma, gap curvature nm, four-gap log contrast',
          *(f'{v:.9g}' for v in (H,np.expm1(H),H/(3*np.sqrt(6)),H*lam[0]*1000,H4)))
    assert H>0 and H4>0
