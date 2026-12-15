from z3 import *
from fractions import Fraction as F
import csv
def test(label,args,want=unsat):
 s=SolverFor('QF_NRA');s.add(*args)
 v=s.check()
 assert v==want
 print(label,v)
a,b,c,d,e,s,t,x,y=Reals("a b c d e s t x y")
test('diagonal supremum',[a<=s,b<=t,c<=x,a+b+c>s+t+x])
test('contact and pole',[a>0,b>=0,c>0,d>0,a*c>b*b,a*(b+d*c)<=(a+d*b)*b])
test('floor factor',[s>=t,t>x,x>=y,(s-x)*(t-y)<(t-x)*(s-y)])
test('increasing slope',[s>x,x>=y,y>=0,(s-y)**2<(s-x)**2])
test('passive additions',[a>0,b>0,c>=0,d>0,a*d<.99*b,b<=d*e,100*a>=99*(e+c)])
test('signed slope control',[a>0,b>0,c<0,d>0,a*d<.99*b,b==d*e,a==e+c],sat)
S=10**10
def interval(l,h):return F(l,S),F(h,S)
def cases():
 for row in csv.reader(open('cert.csv')):
  W,L,_,q,*n=map(int,row)
  if W<16 or W*q!=2*L:continue
  z,Z,M,T,C,tw,K,H,v,R,U,A,fit,*_=map(interval,n[::2],n[1::2])
  yield W,L,z[1],T[0],R[1]
 for row in csv.reader(open('full.csv')):
  W,*n=map(int,row)
  v,c,U,R=map(interval,n[::2],n[1::2])
  T=next(int(r[1]) for r in csv.reader(open('big.csv')) if int(r[0])==W)
  yield W,16*W,4*v[1]**2,F(T,S),R[1]
for W,L,z,T,R in cases():
 y0=F(198,100)**2
 assert T>z>y0
 factor=((T-z)/(T-y0))**2
 ceiling=R/factor
 print(W,L,'residue upper ppm',int(10**6*ceiling)+1)
 test('passive repair',[a>0,b>0,c>=0,d>0,a*R.denominator<=R.numerator*b,d*factor.denominator>=b*factor.numerator,100*a>=99*(d+c)])
for start in [8,12,16,24,32]:
 args=[a>=0]
 for row in csv.reader(open('cert.csv')):
  W,L,_,q,*n=map(int,row)
  if W<start or q!=1:continue
  K,H,A=n[12:14],n[14:16],n[22:24]
  delta=a-RealVal('0.00235164')
  for i in range(2):args.extend([H[0]+delta*A[i]>=RealVal('0.9801')*K[1],H[1]+delta*A[i]<=RealVal('1.0201')*K[0]])
 test('common soft coefficient W >= '+str(start),args,sat)
