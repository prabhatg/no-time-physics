"""Z3 tests of the reduced implications and intentional failure controls."""
from z3 import *
from collections import Counter
count=Counter()
def test(name,expect,*conditions):
 q=SolverFor('QF_NRA')
 q.set(timeout=15000)
 q.add(*conditions)
 result=q.check()
 print(name,result)
 assert result==expect
 count[str(result)]+=1
x,y,b,c,X,Y,m,n,a=Reals('x y b c X Y m n a')
for j,row in enumerate([-2*c,4*b,-10*y,2*x]):
 test('velocity '+str(j),unsat,row==0,[c,b,y,x][j]!=0)
test('survivors',sat,x==0,y==0,c==0,b==0,m==0,X*Y!=0)
test('large-rank cut',unsat,a*X==0,a!=0,X!=0)
test('rank jump',sat,a*X==0,a==0,X==1)
test('normal response',unsat,64*m==0,m!=0)
test('missing order-four variable',sat,n==b*c,n!=0,b==1,c==1)
test('false planar locus',unsat,b*c!=0,n==0,n==b*c)
for w in range(1,9):
 for d,lo,hi,target in [(8,2,6,4),(7,1,4,3)]:
  if lo<=w<=hi:
   test('phase '+str((d,w)),sat if w==target else unsat, x==w,d-x==1+3*y,Or(y==0,y==1,y==2))
r,i,p,q=Reals('Tr Ti Sr Si')
fixed=[2*(r**3-3*r*i*i)==-27,2*(3*r*r*i-i**3)==0]
test('fixed all complex roots',unsat,*fixed,r*r-i*i==0,2*r*i==0)
test('fixed nonreal branch',sat,*fixed,i>0)
test('fixed real branch',sat,*fixed,i==0)
test('fixed degree-six reciprocal failure sign',unsat,*fixed,i==0,-r*r>=0)
def component(t,label):
 P,G,H,A,B,R=Reals('P G H A B R')
 equations=[A==0,B==0,H+A+2*B==3*(A+B),G+H==0,4*P==G+54*t,R==8*P]
 test(label+' radial',unsat,*equations,R!=108*t)
 for j in range(6):
  test(label+' remove hypothesis '+str(j),sat,t==1,R==0,*(equations[:j]+equations[j+1:]))
 return substitute(R==108*t,(R,Real(label+'residual')))
rr,ri=Reals('realresidual imagresidual')
joint=[component(r,'real'),component(i,'imag'),r*p-i*q==-9,r*q+i*p==0]
test('moving complex joint obstruction',unsat,*joint,rr==0,ri==0)
test('complex nonvacuity',sat,*joint,i==1,r==1)
test('null control',sat,rr==108*r,ri==108*i,rr==0,ri==0,r*p-i*q==0,r*q+i*p==0)
W=18*r-3*x*x+r*r*(2*x-X/3)+X*X/174
point=[x==RealVal(1)/3,r==1,X==29,18+2*r*(2*x-X/3)==0,-6*x+2*r*r==0,-r*r/3+X/87==0]
test('compatible active rows',sat,*point)
test('positive critical value',unsat,*point,8*W!=108*r)
test('forbidden constant bypass',sat,*point,2*W-27==0)
print('totals',sorted(count.items()))
