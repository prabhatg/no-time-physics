from z3 import *
from fractions import Fraction as F
def test(label,*args,want=unsat):
 s=SolverFor('QF_NRA');s.add(*args)
 result=s.check();assert result==want
 print(label,result)
a,b,r,L,p,z,v,d,m,n,c,k,x,y=Reals("a b r L p z v d m n c k x y")
test('scalar and spinor tensor',r>=0,2*r**4+5*r*r-2*r**4!=5*r*r)
test('trace contraction',(a+1-r)**2+(1-r)*r!=(a+1)**2-(2*a+1)*r)
T=(a+1)**2*m-(2*a+1)*n
B=(a+1)*m-n
test('matrix',m*T-B*B!=n*(m-n))
test('improvement',T-2*a*B+a*a*m!=m-n)
test('integrated impossibility',m>0,n==3*m,T-2*a*B+a*a*m>=0)
test('positive unregulated control',m>0,n>0,m>n,Or(m*T<B*B,T<=0))
test('separate trace evasion',a==-1/2,m>0,n>m,T>0,m*T<B*B,want=sat)
test('minimal high ratio',m>0,5*n>9*m,a==2,T>=0)
test('tensor high sign',c>0,c<1/4,k==1-4*c,Or(k<=0,k>=1))
test('minimal integral obstruction',m>0,n==3*m,a==2,T>=0)
test('exotic evasion',a==12,m>0,n==6*m,T>0,m*T<B*B,want=sat)
test('unbounded ratio obstruction',a>=2,2*a+1>0,m>0,n>0,(2*a+1)*n>(a+1)**2*m,T>=0)
# h(r) from series. r=u-1, d=h-1.
test('initial monotonicity',p>=5/4,p<=2,k>=0,Or(k+p<=0,k+p>=k+5/2))
test('early bound',r>0,L>=8,p>=5/4,p<=2,
     2*p*r*r<5*L*L,5*d*L*L<=2*p*r,r*d>=1)
test('late bound',r>0,L>=8,p>=5/4,p<=2,
     2*p*r*r>5*(L*L+r),5*d*(L*L+r)>=2*p*r,r*d<=1)
test('below threshold',r==1,L>=8,p>=5/4,p<=2,5*d*L*L<=2*p*r,r*d>=1)
test('quarter missed control',r>=16,10*d>=1,r*d<=1)
f=t=F(1)
for i in range(3):
 t*=F(5+4*i,10+4*i)*F(8,9)
 f+=t
test('high energy minimal sign',r>=512,f.denominator*x>=f.numerator,5*r*x<=9*(1+r))
test('arbitrary polynomial inverse',z>0,k>0,y>k,x*y*z==1,z*x*k>=1)
test('frequency bracket',k==1-4*c,c==Q(1,6),x<k,y>k,Or(k-x<=0,k-y>=0))
test('inverse discontinuity',z>0,v<0,n*(x*x+v*v)==-v,n<=0)
test('massless scalar and tensor factors',n>0,c*n==-1,k*n==2,2*c+k!=0)
test('stress absorption',m>0,n>0,a==2,5*n>9*m,z>0,
     v==z*T,c*(x*x+v*v)==-v,c<=0)
