"""Exact real and integer consistency checks, explicit attacks and replay."""
import z3 as z
from collections import Counter
from fractions import Fraction
import csv
Q=z.Q
x,y,u,v,r,w,d,a,b,c,e,g,t,h,j,k,m,n,s,p=z.Reals('x y u v r w d a b c e g t h j k m n s p')
sq=lambda x:x*x
statuses=[];queries=[];models={}
def ask(name,goal,*hyp,want='unsat'):
    S=z.Solver();S.set(timeout=15000)
    S.add(*hyp,goal if want=='sat' else z.Not(goal))
    queries.append('; '+name+'\n'+S.sexpr()+'(check-sat)\n(reset)\n')
    result=str(S.check());statuses.append(result)
    print(name,result,flush=True)
    assert result==want,name
    if want=='sat':
        M=S.model();models[name]=M
        print(' '.join(sorted(str(i)+'='+str(M[i]) for i in M)))
def case(name,*conditions):ask(name,z.BoolVal(True),*conditions,want='sat')
# Differential identities, including regularity failures.
ask('radial projection',sq(n+1)-2*n*(n+1)+sq(n)-1==0)
ask('first derivative',b==-a/2,a+2*b==0)
ask('second derivative',c==a/6,b*3==-a,2*c==-b)
ask('transfer',t*b==x-a,x==a+t*b)
ask('integral',x==a-y-t*b,x+y==a-t*b)
ask('ray',a+2*m+n==b,a==b+w+u,m==-u,n==u-w)
ask('flow',x+2*y+2*t*u+2*t*c+t*t*v==0,x+2*y+t*u==0,u+2*c+t*v==0)
ask('regular residual',e==0,t>0,e*t*t==0)
case('singular patch',t==2,b*t*t==1,b>0)
ask('C lower secant',a-x<=2*u,a-x==2*m+n,m==u-j-n,j>=0,n>=0)
ask('C upper secant',2*u<=a-x+3*v,a-x==2*m+n,m==u-j-n,j<=v,n<=v)
ask('offset sign',x>b,a==x+2*t*b+t*t*c,2*t*x>a-x,t>0,c>=0)
ask('origin sign',u>v,a-x==2*m+n,m==u-j-n,j>=0,n>=0,a-x>2*v)
case('without C',a==14,x==Q(3782,289),t==Q(1,32),b==12,
     a-x==2*t*b-2*t*j-n,j==0,n<0)
ask('global eps',x>=0,x==(1-u)*a+u*b,u>=0,u<=1,a>=0,b>=0)
ask('two pole determinant',(m+n)*(m*x*x+n*y*y)-sq(m*x+n*y)==m*n*sq(x-y))
ask('mixture bound',-e<=e*(x-y),0<=x,x<=1,0<=y,y<=1,e>=0)
ask('mixture flip',(8-e)*Q(3,2)+e*s==16,e*(s-Q(3,2))==4)
ask('phase crossing',3*sq(1+t*k)==4,6*sq(1+t*k)==8)
ask('unique root',t==s,t>=0,s>=0,k>0,3*sq(1+t*k)==4,3*sq(1+s*k)==4)
ask('order slope',a-b==6-8*w,a==6+8*n*w,b==8*(n+1)*w)
case('allowed contact',s>=0,s<=1,x==14,y==16-4*s,x>y)
case('same origin',a==14,b==16,c==12,b>a,a>c)
case('unknown extra hyper term',x==0,y>0,c==x+y)
ask('flat channel',b==0,t>0,t*b==a-a)
# Records and correlated errors
ask('mean lower',x>=a-e,x>=b-e,b>=a)
ask('mean upper',x<=a+e,x<=b+e,b<=a)
ask('positive record',x>y,x>=a-e,y<=b+e,a-b>2*e)
ask('negative record',x<y,x<=a+e,y>=b-e,b-a>2*e)
ask('same calibration',x*c-y*c>0,x>y,c>0)
ask('same offset',x+k-(y+k)==x-y)
case('uncertified sign',x>=-1,x<=1,y>=-1,y<=1,x<0,y>0)
# Independent tags and sharp adversarial couplings
ask('conditional odds',49*x==256*y,x==320*g*452*h,y==245*h*113*g)
ask('conditional fraction',305*x==256*(x+y),49*x==256*y)
ask('origin efficiency alias',Q(9,16)*Q(64,49)==Q(36,49))
case('selection efficiency',r>0,r<=1,s==1,r*64<s*49)
q=z.Real('q')
ask('binary dependence',x-y==p-q,p==w+x,q==w+y)
ask('complete no reversal',x>y,p==Q(64,113),q==Q(1,5),p==w+x,q==w+y)
ask('retained sharp bound',433*x>=320*(x+y),x-y==Q(207,565),y<=Q(113,565))
def mn(x,y):return z.If(x<=y,x,y)
def mx(x,y):return z.If(x>=y,x,y)
# next a,b are origin R,D, c,d offset R,D
conditions=[a>=0,b>=0,c>=0,d>=0,a+b<=1,c+d<=1]
Y=mn(b,c);X=mx(0,a+d+Y-1);Z=mn(a,c-Y);W=mn(b-Y,d-X)
table=[[Z,X,a-Z-X],[Y,W,b-Y-W],[c-Z-Y,d-X-W,1-a-b-c+Z+Y-d+X+W]]
ask('attainable',z.And(*[v0>=0 for row in table for v0 in row]),*conditions)
ask('columns',z.And(*[sum(col)==val for col,val in zip(zip(*table),[c,d,1-c-d])]),*conditions)
ask('min gap',X-Y==mx(-Y,a+d-1),*conditions)
ask('all couplings',x-y>=X-Y,x>=0,y<=c,y<=b,x-y>=a+d-1,*conditions)
ask('guarantee',(X>Y)==(a+d>1),*conditions)
ask('threshold',(X>Y)==(772*h>565),*conditions,a==h*Q(64,113),b==h*Q(49,113),c==h/5,d==4*h/5)
ask('zero coverage',x==0,x>=0,y>=0,x+y==0)
case('half reversal',a==Q(320,1130),b==Q(245,1130),c==Q(113,1130),d==Q(452,1130),X<Y)
case('unknown history',a==Q(64,113),c==Q(1,5),x==a-u,y==c-u,u==c,y==0)
case('false completion',x==0,y==0,g>0,g<1)
ask('channel ordering',b*b>a*a,b>a,a>0)
ask('score products',x*y>u*v,x>u,y>v,u>=0,v>=0)
ask('three readings origin',b>a,a>=14-Q(1,1000),a<=14+Q(1,1000),u<=Q(3782,289)+Q(1,1000),b>=16*(a-u))
ask('three readings offset',b<x,x>=8-Q(1,1000),a<=14+Q(1,1000),b<=a-x)
ask('conditional threshold',x>y,x-y>=h*(1+p-q)-1,p>=Q(52038,100000),q<=Q(36022,100000),116016*h>100000)
case('signed mass bug',x*(u+u+d)<(u+d)*(x+y),x-y>=d,d>0,y<=u)
ask('worst binary',x*(u+u+d)>=(u+d)*(x+y),x-y>=d,d>0,y<=u,y>=0)
def vals(label,*args):return [models[label].eval(arg).as_fraction() for arg in args]
X0,Y0,U0,D0=vals('signed mass bug',x,y,u,d)
assert Y0<0 and X0*(2*U0+D0)<(U0+D0)*(X0+Y0)
T,B=vals('singular patch',t,b)
assert B*T*T==1
A,T,F,J,S,H=vals('without C',a,t,x,j,n,b)
assert A-F==2*T*(H-J)-S and H<A and S<0
X1,Y1,S1=vals('allowed contact',x,y,s)
assert X1>Y1==16-4*S1 and 0<=S1<=1
A,B,C=vals('same origin',a,b,c);assert B>A>C
X1,Y1,C=vals('unknown extra hyper term',x,y,c);assert C==X1+Y1>0
X1,Y1=vals('uncertified sign',x,y);assert -1<=X1<0<Y1<=1
R,S=vals('selection efficiency',r,s);assert 64*R<49*S
A,B,C,D=vals('half reversal',a,b,c,d)
assert max(0,A+D+min(B,C)-1)==0<min(B,C)
A,C,U,X1,Y1=vals('unknown history',a,c,u,x,y)
assert A-U==X1 and C-U==Y1==0 and X1>0
X1,Y1,G=vals('false completion',x,y,g)
assert X1+Y1==0 and 0<G<1
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
