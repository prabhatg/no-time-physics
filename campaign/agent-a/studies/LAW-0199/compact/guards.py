from z3 import RealVal as Q, Reals, SolverFor, Or, sat, unsat

print('QF_NRA universal guards via negation')
def test(label,*bad,expect=unsat):
    s=SolverFor('QF_NRA')
    s.add(*bad)
    res=s.check()
    print(label,res)
    assert res==expect
x,y,z,a,b,c,d,u,v,k,r=Reals('x y z a b c d u v k r')
test('angular Fourier deficit',x>=0,x<=1,y>=0,x*x<=y*(1-x*x),
     2*(1+y)*(1-x)<1)
test('thin cuts denominator',x>0,y>=0,y<=400*x,205*x+8*y>3405*x)
test('weighted reciprocal induction',a>=0,b>=0,c>=0,a*b>=c*c,x>0,y>=0,
     (a+1/x)*(b+x*y*y)<(c+y)**2)
test('row norm from return cap',x>=0,x<=Q(17)/12,
     4*2*Q(5)/27 * 6*4*x>=100)
test('static denominator removal',x>=0,y>=0,y*y<=2,x<=1, Q(151)/100*(x+y)>=4)
test('preparation cost',a>=0,b>=0,c>=0,d>=0,c*c<=a*b,d*d<=x*y,
     x>=0,y>=0,c+d>0,(c+d)**2>(a+x)*(b+y))
test('sinc polynomial monotone',x>=Q(3)/8,x<=Q(11)/7,
     1-x*x/6+x**4/120>=Q(49)/50)
test('one branch obstruction',k>=Q(1)/8,k<=Q(1)/2,x>=3,x<=Q(22)/7,
     Or(k*x<Q(3)/8,k*x>Q(11)/7))
test('edge phase calibrated',0<r,r<=1,r**4>=Q(15)/16,r**36<=Q(1)/2)
test('independent exponential ceiling',z>0,z<1,z**4==Q(15)/16,
     z**36>=Q(3)/5)
test('integer branch null',a==1,b==1,a*b>Q(49)/50,expect=sat)
test('shell Cauchy budget',x>0,y>0,r>0,x*y>=r*r,x<=40860,40860*y<r*r)
test('cap normalization no assumed sign',a>=0,b>=0,x>=0,y>=0,
     x<=a,y<=b,x*y>a*b)
test('best harmonic L2 error',a>=Q(99)/100,b>=0,b*b==2-2*a,7*b>=1)
test('product telescoping',a>=0,b>=0,c>=0,d>=0,7*a<=1,7*b<=1,7*c<=1,7*d<=1,
     a+b+c+d>=Q(99)/100)
