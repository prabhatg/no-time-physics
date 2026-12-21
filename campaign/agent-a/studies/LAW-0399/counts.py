"""Massless field ledger, matched proper-time and other prescriptions separated."""
from z3 import Real,Int,Solver,unsat,sat
from flint import ctx,arb
ctx.prec=160
def show(t):
    assert t.rad()<arb('1e-34')
    return '%.9f'%float(t)
pi=arb.pi()
heat=1/(24*pi)
edge=arb(2).sqrt()*heat
kick=-1/(4*pi*arb(6).sqrt())
cases=[('SM',4,45,12),('SM+3N',4,48,12),('two_Higgs',8,45,12),
       ('MSSM',98,61,12),('SM+2Dirac',4,49,12),('SM+dark_U1+2Dirac',4,49,13),
       ('SM+dark_U1+4Dirac',4,53,13),('SM+79Weyl',4,124,12),
       ('SM_no_gluons',4,45,4),('SM_no_quarks_gluons',4,9,4)]
print('case real_s Weyl vector W proper_percent sharp_percent contact_kick_only_percent')
for name,s,f,v in cases:
    w=f-4*v
    print(name,s,f,v,w,*(show(100*u) for u in (w*heat,w*edge,s*kick)))
print('kick normalizations M2 and S/A per scalar',show(kick),show(2*pi*kick))
for name,u in [('heat',heat),('sharp',edge)]:
    print(name,'real threshold',show(1/u))
    n=next(i for i in range(1,100) if (i-3)*u>=1)
    assert (n-4)*u<1
    print('extra Weyl from conformal SM to reach or exceed unity',n)
print('counterfactual vector +2 and zero scalar contact included as cancellation',show(69*heat*100))
print('color fermions +36 and gluons -32 net percent',show(4*heat*100))
print('gauge sign crossover if each vector contact -6t',show(arb(69)/72))
def test(title,expected,*conds):
    S=Solver();S.add(*conds)
    v=S.check()
    print(title,v)
    assert v==expected
g,h,x,y,m,v=[Real(s) for s in 'g h x y m v'.split()]
f=Int('extraWeyl')
test('strict shared density with nonzero response and unequal coupling',unsat,x!=0,g!=m,(m-g)*x==0)
test('two independent species directions',unsat,2*g+3*h==5*m,3*g+h==4*m,g!=m)
test('single direction misses a compensated pair',sat,m*6==1,g==0,h==2*m,g+h==2*m)
test('changing the volume functional at minimal coupling',sat,g==0,m*6==1,x==1,2*v+3*(m-g)*x==0,v==-1/4)
test('minimal residual counterterm',sat,g==0,m*6==1,y==-1/2,3*(m-g)+y==0)
test('three or fewer extra Weyls cannot flip sign',unsat,f>=0,f<=3,-3+f>0)
test('four extra Weyls suffice',sat,f==4,-3+f>0)
test('no slow roll for positive F at conformal value',unsat,x>0,x<6,x>8)
