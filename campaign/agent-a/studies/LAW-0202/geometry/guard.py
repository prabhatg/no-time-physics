from z3 import *
import csv
def test(label,*terms,expected=unsat):
 s=SolverFor("QF_NRA")
 s.add(*terms)
 v=s.check()
 print(label,v)
 assert v==expected
a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d e f g h i j k l m n p q r s t u v w x y z')
test('volume',a>0,b>0,a**3*b==1,a*a*b/a!=1/(a*a))
test('unit transmission',r>0,w>0,w**3*r**4==1,w**3!=1/r**4)
test('vacuum curvature',f>=0,h>=0,m>0,f+h>0,(2*h+8*f)*(m+f+h)-(2*f-h)**2<=(h+4*f)*(m+f+h))
test('square difference',x>0,y>0,1/(8*x**3)+1/(8*y**3)-1/(2*x*y*(x+y))!=(x-y)**2*((x+y)**2+x*y)/(8*x**3*y**3*(x+y)))
# periodic integration by parts for the lapse. X,Y,Z here are integrated terms.
# X=<v²/X>, Y=<(2f-H)cos/X³>, Z=<(2f-H)v²/X³>
test('lapse',4*x+y-3*z==0,b==-x/2+(-y+z)/8,4*b!=-z)
test('permutation', (x-y)*(x*(1-x)-y*(1-y))!=(x-y)**2*(1-x-y))
test('tilted skew weight',z>=0,r>=0,(z-r)*x>=0,(z**3-z*r**2)*x<0)
test('reflection',m>0,x>0,y>0,x<y,x*x*m>=y*y*m)
test('binomial majorant',n>=0,(2*n+5)**2*(n+1)>4*(n+2)**3)
test('limit',a>0,a>=108505043,a<=108962481,b>=50854287,b<=51311725,Or(1000*b<466*a,1000*b>473*a))
test('common result',a+b>0,a>0,b<0,a==-b)
test('heat identity',q>0,t>0,x==q*t,a==2*f,
 b==2*(1-2*f-x*f/2),v==2*(1-f-x*f/2),Or(b!=v-a,b>=-a),v<0)
test('turnover',x>=64,y>0,y*(3*x+4)<4,2*x+4-y*(3*x+4)<=2*x)
test('positive Stieltjes',m>0,z>2*m,c>0,2*m*c==1,z*c<=1)
test('weak floor',m>0,z>0,c>0,2*m*c==1,10**10*z<=25694988794*m,10**10<7783618883*c*z)
test('density population',a>0,b>0,x>0,2*x*a*b/(a*a+b*b)>x)
test('loss identity',x>0,y>0,2*x*y*(1-2*x*y/(x*x+y*y))<0)
f=list(csv.DictReader(open('dec.csv')))
assert len(f)==54 and all(r['pass']=='0' and int(r['A'])>0 and int(r['B'])<0 for r in f)
assert all(len(set(r['m100'] for r in f if int(r['t'])==t))==3 for t in [1,2,4])
print('54 finite graph Hessians, 0 magnitude passes')
h=list(csv.reader(open('heat.csv')))
assert len(h)==32 and all(r[-2]=='1' for r in h[1:6])
assert [int(r[0]) for r in h[1:6] if r[-1]=='1']==[4]
assert len([r for r in h[7:] if r[-2]=='1'])==6
print('nearest copy tests pass, fixed count limited to calibration, 6 paired ratios pass')
