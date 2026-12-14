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
# Local physics. Domain restrictions are per-query, no approximate reals.
ask('weight count',x==8,2*y==x,y==4)
ask('conformal',x+10*y==18*y,x-8*y==0)
ask('no simultaneous zero',x+10*y>0,x-8*y==0,y>0)
ask('orientifold projection',z.And(a==6,b==4),2*a==10+2,2*b==10-2)
ask('normalization',a+4*b==0,a==8,b==-2)
ask('angle duplication',(1+x*x)**2==(1-x*x)**2+4*x*x)
ask('Wick',sq(x*x+y*y)==sq(x*x-y*y)+4*x*x*y*y)
ask('regulator',4*m*m*t==m*m*r,r==4*t)
ask('combined log',8*(x+4*a)-32*(y+a)==8*(x-4*y))
ask('odd projection',a+b-(a-b)==2*b)
ask('closed odd denominator',x/(1-x)-x*x/(1-x*x)==x/(1-x*x),0<x,x<1)
ask('duplication',sq(x+y)+sq(x-y)==2*(x*x+y*y))
ask('theta shift',-(a-b)+(a+b)==2*b)
ask('jacobi reduction',-(u-v-w)+(u+w)==3*w,v==w)
ask('product monotone',a*c<b*d,0<a,a<b,0<c,c<=d)
ask('normalized',z.And(2<y,y<6),0<x,x<1,y==2+4*x)
ask('R combination',3*(y-2)==16*a-4*b,3*x==4*a-b,y==2+4*x)
ask('mass scan upper',16*y<x,x==2+4*a,16*y==2+4*b,a>b)
ask('mass scan lower',48*y>x,x==2+4*a,16*y==2+4*b,a<1,b>0)
ask('lattice reversal',16*v>u,u<=6*256+48*Q(256,81)*Q(3,2),v>=32*(2+4*Q(41,49)))
ask('DD matching',2*a-b==0,b==2*a)
ask('anomaly',8*x==6,24*x==5*2+8)
ask('hyper all plus',a+2*b==0,a==-2*b)
ask('same moment',c==1,6*c*c==6,c>=0)
ask('mixed cubic signs',x**3*y+x**3*(-y)==0)
ask('mixed square',sq(x*y)+sq(x*(-y))==2*x*x*y*y)
ask('complex phases real',1+2*x==0,x==-Q(1,2))
ask('complex phases squared',1+2*(x*x-y*y)==0,2*x==-1,4*y*y==3)
ask('Ricci ambiguity',2*(a+4*c)-(b+2*c)==6*c,b==2*a)
ask('bias hierarchy',1-2*a*x<1-b*x,2*a>b,x>0)
ask('stability',1-2*a*x>0,2*a*x<1)
ask('magnetic reversal',sq(b*k)==sq(-b*k))
ask('DD leading force',-24*x*x/v**5<0,x>0,v>0)
ask('TT lower root',u*v*r*r-w*r<0,w>u*v*r,r>0)
ask('mixing polynomial',(x-u*r-a)*(x-v*r-c)-w*r==
      x*x-x*((u+v)*r+a+c)+u*v*r*r+(u*c+v*a-w)*r+a*c)
ask('slope',(4*s+t-(s+t))==3*s)
ask('intercept',4*(s+t)-(4*s+t)==3*t)
ask('extrapolate',3*(9*s+t)==8*(4*s+t)-5*(s+t))
D=lambda R:p*R*R+d*R+t
ask('det leading',5*D(1)-8*D(4)+3*D(9)==120*p)
ask('unordered roots',z.Or(z.And(u==a,v==b),z.And(u==b,v==a)),u+v==a+b,u*v==a*b)
ask('calibration',u+a==1,u==1-d,a==d)
ask('second',4*u+a==4-3*d,u==1-d,a==d)
ask('third',9*u+a==9-8*d,u==1-d,a==d)
ask('quadratic rival',(9-1)*(9-4)*d==40*d)
ask('fixture positive',((1-d)*r+d)*r-d*r>0,r>=1,d>0,d<1)
ask('trace error',x*x-y*y<=e*(4+e),0<=y,y<=2,e>=0,x>=0,x<=y+e)
ask('edge separation',3*d>8*e,d==Q(1,10000),e==Q(8,1000000))
ask('phase separation',8*d>18*e,d==Q(1,10000),e==Q(16,100000000))
ask('dispersion test',40*d>18*e,d==Q(1,100000),e==Q(8,1000000))
i,jj,nn,pp=z.Ints('i jj nn pp')
ask('gate quantization',z.And(nn*pp-i<pp,i-nn*pp<pp),jj>=0,jj<pp,nn*pp<=i+jj,i+jj<nn*pp+pp)
ask('invert counter',((i+1)%4194304+4194303)%4194304==i,i>=0,i<4194304)
ask('schedule invariance',(a+b)+c==a+(c+b))
ask('count blind',x+y==u+v,u==x+d,v==y-d)
# Satisfiable attacks. Rational inputs keep witnesses replayable outside the solver.
case('log only',x==8,y==1,x==8*y,x+10*y!=0)
case('other multiplet equal moment',c>0,6*c*c==6,v==2)
case('other charge',c>=0,c*c==4,a==6,b==2*a*c*c,b!=2*a)
case('hidden hyper self',a==6,b==2*a,c==2*a,c!=a)
case('invisible Ricci',a==1,b==2*a,c==1,2*(a+4*c)!=b+2*c)
case('mixed equal cones',u==1,v==1,r==1,w==Q(1,10000),(x-u*r)*(x-v*r)==w*r,x<1)
case('infrared breakdown',u==1,v==1,r==Q(1,20000),w==Q(1,10000),u*v*r*r-w*r<0)
case('one mode blind',d==Q(1,10000),u==1-d,a==d,u+a==1,4*u+a!=4)
case('two modes blind',p==Q(1,100000),D(1)==0,D(4)==0,D(9)!=0)
case('count sum loss',x==10,y==12,u==11,x+y==u+v,x!=u)
case('constant contact',x==1,y==1,a==2,b==3,x+a<y+b)
case('dilation',x==2,y==3,u==4,x*y==u*v,y!=v)
def val(name,*items):return [models[name].eval(v).as_fraction() for v in items]
H,W=val('log only',x,y)
assert H-8*W==0 and H+10*W==18
C,V=val('other multiplet equal moment',c,v)
assert C==1 and V==2
A,B,C=val('other charge',a,b,c)
assert B==48 and C==2 and A==6
A,B,C=val('hidden hyper self',a,b,c)
assert B==2*A and C==2*A
A,B,C=val('invisible Ricci',a,b,c)
assert 2*(A+4*C)-(B+2*C)==6
F,=val('mixed equal cones',x)
assert F==Fraction(99,100)
R,W=val('infrared breakdown',r,w)
assert R*(R-W)<0
U,A=val('one mode blind',u,a)
assert U+A==1 and 4*U+A==4-Fraction(3,10000)
P,D1,T=val('two modes blind',p,d,t)
assert [P*j*j+D1*j+T for j in [1,4,9]]==[0,0,Fraction(40,100000)]
X,Y,U,V=val('count sum loss',x,y,u,v)
assert X+Y==U+V and X!=U
X,Y,A,B=val('constant contact',x,y,a,b)
assert X+A<Y+B
X,Y,U,V=val('dilation',x,y,u,v)
assert X*Y==U*V and Y!=V
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
