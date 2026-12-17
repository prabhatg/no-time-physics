from flint import arb,ctx
import z3 as z
ctx.prec=180
m=arb('10.7819495619 +/- 1e-9')
v=arb('1180484.28888 +/- .0001')
C=arb.pi()**4/90
ga=m**3/(32*arb.pi()*v**2)
H0=arb('1e-18')
for slope in ('2','3'):
    L=arb(slope)
    b=m*m/(2*L)
    tau=8*m*ga*L/(C*H0)*(-b).exp()/(2*b-2)
    print('L',slope,'tauBound',tau.str(12),'survivalFloor',(-tau).exp().str(12))
    if slope=='2':assert tau<arb('.00001')
p,q,r,x,y,c,a=z.Reals('p q r x y c a')
def test(name,expected,*assume):
    s=z.SolverFor('QF_NRA')
    s.add(*assume)
    result=s.check()
    print(name,result)
    assert result==expected
test('box',z.unsat,p>=0,2*p<=1,q>=0,q<=32,r>=10,a>=1,4*p*q>=r*r*a*a)
test('hard',z.sat,p==5,q==6,r==z.RealVal('10.782'),c>-1,c<1,2*p*q*(1-c)==r*r)
test('tail',z.sat,p==z.RealVal('1/2'),q==60,r==z.RealVal('10.782'),c>-1,c<1,2*p*q*(1-c)==r*r)
test('logbound',z.unsat,a>=1,2*(a-1)>a*a-1)
test('equalStress',z.sat,x>0,x<1,y>0,y<1,p==1,q==7,x*p**3==y*q**3,4*p**2<116,4*q**2>117)
test('hiddenWithCounts',z.unsat,x>0,y>0,p>0,q>0,x*p**3==y*q**3,x*p**2==y*q**2,p!=q)
test('threeBins',z.sat,x>0,y>0,r>0,x+y*7**3==r*3**3,x+y*7**2==r*3**2,x<1,y<1,r<1)
