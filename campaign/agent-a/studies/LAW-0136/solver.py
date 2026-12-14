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
# Unless specified, symbolic reals. Positive domains avoid singular sheets.
ask('warp kinetic',k*h*w==t*w,k*h==t)
ask('C4 subtraction',(r+c-c)*(p+c-c)==k*k,r*p==k*k)
ask('offset changes ratio',(p+c)*r!=(r+c)*p,c!=0,p!=r)
ask('pressure shifted',(r+c)*(p+c)-r*p==c*(r+p+c))
ask('cone',p*(k+x)==k*r,r*r==k*(k+x),r*p==k*k,r>0)
ask('BI tilted speed',w==v,(k+x)*w==k,(k+x)*v==k,k>0,x>=0)
ask('radial source',a<0,a*8*k*k==-x*x,k>0,x>0)
ask('warp positive',k<t,k*h==t,h>1,t>0)
ask('octic tensor',v==0,v==5*b,2*v==6*b,v==b)
ask('octic projection',5*v-v!=0,v>0)
ask('lambda invariance',(2*n)*(a/2)==n*a)
ask('double N fixed q',sq(2*n*a)==4*sq(n*a))
ask('hyper',16*a+14*a==28*a+2*a)
ask('angle norm',
    sq(x-y)+sq(1+x*y)==(1+x*x)*(1+y*y))
ask('relative cubic',x**3-y**3==(x-y)*(x*x+x*y+y*y))
ask('wick',sq(x*x+y*y)==sq(x*x-y*y)+4*sq(x*y))
ask('theta quartic',sq(x-y)*sq(x+y)==sq(x*x-y*y))
ask('atan quartic',x*x*(y*y-x*x)+y*y*(x*x-y*y)==-sq(x*x-y*y))
ask('canonical W',4+w-6==w-2)
ask('log cancels',a+c-(b+c)==a-b)
ask('no tuning',2*(a-b)!=d,d==0,a>b)
ask('counterterm required',d>0,2*(a-b)==d,a>b)
ask('W strict',w>2,w==2+48*x+y,x>0,y>=0)
ask('odd product',2*x/sq(1+x)+2*x/sq(1-x)==4*x*(1+x*x)/sq(1-x*x),x>0,x<1)
ask('closed leading coefficient',48*x/(1-x)>48*x,0<x,x<1)
ask('open margin',24*Q(22,7)*(x*(1+4*x+x*x)/((1-x)**4)-6*x*x)<4,x==Q(1,23))
ask('closed derivative',2*k-2*t>0,k>=3,t>0,t<=1)
ask('weighted strict',x*a+y*b<x*c+y*d,x>0,y>=0,a<c,b<=d)
ask('steeper fall',16*u<v,16*u==a,v==b,a<b)
ask('normal pressure',u==-1/t,(1+u*x)*(t+x/2)==t-x/2+u*x*x/2,t>0,x>0)
ask('product residual',(1-a*x-b*x*x)*(1+a*x+3*b*x*x)==1+(2*b-a*a)*x*x-4*a*b*x**3-3*b*b*x**4)
ask('photon normal gap',(1-2*a*x)-(1-b*x)==-(2*a-b)*x)
ask('speed sign',1-2*a*x<1-b*x,x>0,2*a>b)
ask('endpoint null',sq(x-y)==0,x==y)
ask('opposite endpoint',sq(x-y)==4*x*x,y==-x)
ask('DD Ward',v==a,u==a*x,u==v*x,x!=0)
ask('relative modulus log',d<0,d*m==-k,m>0,k>0)
ask('mix trace',(x-u*r)*(x-v*r-m)-b*r-d*x==
    x*x-((u+v)*r+m+d)*x+u*v*r*r+(u*m-b)*r)
ask('slope extraction',a==u+v,a+b==u+v+m+d,b==m+d)
ask('curvature extraction',c==u*v,2*c==(4*u*v+2*b)-2*(u*v+b))
ask('unordered roots',z.Or(z.And(u==a,v==b),z.And(u==b,v==a)),u+v==a+b,u*v==a*b)
ask('instability',(u*v*r+u*m-b)*r<0,r>0,b>u*(v*r+m))
ask('first mass mimic fails',a!=d,a==16*d,d>0)
ask('band excludes zero',a-e>0,a>=Q(695,16000),e==Q(1,50))
ask('two bands separated',a-e>e,a>=Q(695,16000),e==Q(1,50))
ask('second bias',sq(2*x)*a==4*sq(x)*a)
ask('reverse',sq(-x)*a==sq(x)*a)
ask('zero field',a*x*x==0,x==0)
ask('overlap total',(x+d)+(y-d)==x+y)
ask('finite branch',1-2*a*x>0,a*x<Q(1,2))
ask('scalar trace invisible',x*y==0,y==0)
ask('positive lag',u>0,u==a*x,a>0,x>0)
ask('no unique duration',a*b==u*v,u==2*a,v==b/2)
# SAT fixtures use rational inputs, replay derived readouts independently.
case('offset',k==1,c==1,r==2,p*r==k*k,(p+c)*r!=(r+c)*p)
case('polarization',a==b,a==2,c==1,2*a!=c)
case('free stiffness',a==3,b==1,2*(a-b)==d,d>0)
case('tuned',a==16,c==a,16*d==a,c!=d)
case('tracking',a==16,16*d==a,c==a,e==d,c!=e)
case('single momentum',u==1,v==1,m==1,b==Q(5,16),d==0,
     x==Q(3,4),(x-u)*(x-v-m)==b+d*x)
case('hidden phase',a==Q(7,10),b==-a,a+b==0)
case('unstable',u==1,v==1,r==1,m==1,b==3,(u*v*r+u*m-b)*r<0)
case('overlap',a==1,b==3,c==2,d==2,a+b==c+d,a!=c)
case('DD trace',a==1,b==2,x==0,a*x==b*x,a!=b)
def values(name,*args):
    return [models[name].eval(v).as_fraction() for v in args]
K,C,R,P=values('offset',k,c,r,p)
assert (P+C)/(R+C)==Fraction(1,2) and P/R==Fraction(1,4)
A,B,C=values('polarization',a,b,c)
assert 2*A-C==2*B-C==3
A,B,D=values('free stiffness',a,b,d)
assert D==2*(A-B)==4
A,C,D=values('tuned',a,c,d)
assert C-D==15 and A==C
A,C,D,E=values('tracking',a,c,d,e)
assert A==C and D==E==A/16
U,V,M,B,D,F=values('single momentum',u,v,m,b,d,x)
assert (F-U)*(F-V-M)==B+D*F and F!=U
A,B=values('hidden phase',a,b)
assert A+B==0 and A!=0
U,V,R,M,B=values('unstable',u,v,r,m,b)
assert U*R*(V*R+M)-B*R==-1
A,B,C,D=values('overlap',a,b,c,d)
assert A+B==C+D and A!=C
A,B,X=values('DD trace',a,b,x)
assert A!=B and A*X==B*X
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
