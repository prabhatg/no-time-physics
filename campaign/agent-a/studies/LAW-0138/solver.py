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
# Physical contacts and mode sum
ask('Ricci shift',a+4*c+4*r+2*k-2*(b+c+e+2*r+k)==a-2*b+2*(c-e))
ask('TT filter',a+2*k-2*(b+k)==a-2*b)
ask('Ricci filter',a+4*c-4*(b+c)==a-4*b)
ask('two shifts',z.And(k==0,c==0),4*c==2*k,c==k)
ask('KK minor',(g*g+h*h)*(x*x+y*y)-sq(g*x+h*y)==sq(g*y-h*x))
ask('unequal shape',2*g*(g-h)>0,g>h,h>0)
ask('split protected',a+4*c-(b+4*c)==a-b)
ask('stress',sq(x+y)==sq(x-y)+4*x*y)
ask('RRW counting',2*d>=12,2*d>=4+4+2+2)
ask('trace sector',a-2*b==3*k,a==5*k,b==k)
ask('tt tune',a-2*b==0,a==2*k,b==k)
# coupled normalized amplitudes (x+iy,u+iv)
X=-a*y+g*u
Y=a*x+g*v
U=-g*x
V=-g*y
ask('unitarity',x*X+y*Y+u*U+v*V==0)
ask('generator square',sq(a/2)+sq(g)>=0)
ask('slab determinant',c*c+p*p+u*u==1,
    p==d*s,u==g*s,c*c+s*s*(d*d+g*g)==1)
ask('echo split',4*p*p*u*u!=4*c*c*u*u,u!=0,p*p!=c*c)
ask('two-channel wedge',(a*x+b*y)*(c*u+d*v)-(a*u+b*v)*(c*x+d*y)==(a*d-b*c)*(x*v-y*u))
ask('same-rail boson',a*d+b*c!=a*d-b*c,b*c!=0)
ask('rephase',x+2*d-2*(p+d)==x-2*p)
ask('conjugate invariance',(-g)*(-g)==g*g)
ask('caustic bound',1-t*k>0,t>0,k>=0,t*k<1)
ask('slope bracket',z.And(p<=k,k<=p/m),m>0,p>=m*k,p<=k)
ask('single tap',x*y<=w*y,x<=w,y>=0)
ask('partition gap',(y-x)*p+(b-a)*r<=d*(p+r),
    p>=0,r>=0,y-x<=d,b-a<=d)
ask('mesh refinement',(c-a)*p+(b-c)*r<=(b-a)*(p+r),p>=0,r>=0,a<=c,c<=b)
ask('noise budget',(x*p+(y-x)*r)<=y*e,p<=e,r<=e,y>=x,x>=0)
ask('lens lower',k<Q(71,200),k==Q(1,4)+Q(1,10))
ask('lens upper',k>Q(71,200),k==Q(4,75)+Q(1,8)+Q(2,15)+Q(1,20))
ask('lens ambiguity',z.And(p<Q(71,200),m*Q(71,200)<p),p==Q(3,10),m==Q(1,2))
ask('branch sensitivity',-a*x*x*g<0,a>0,x>0,g>0)
ask('causal veto',t<u,t<=v,v<u)
ask('spacelike flat',x*x>t*u,t==Q(1,2),u==1,x==1)
# Observer bands general hypotheses in physical units
ang=3*(k-Q(71,200))+e
ask('low guard',z.And(ang<=-Q(55,100),ang>=-Q(255,100)),k>=0,k*954<=90,e<=Q(1,50),e>=-Q(1,50))
ask('high guard',z.And(ang>=Q(55,100),ang<=Q(255,100)),k>=Q(572,1000),k*695<=575,e<=Q(1,50),e>=-Q(1,50))
ask('sign threshold', (1+x)/2>=Q(3,4),x>=Q(1,2))
ask('complement threshold',1-(1+x)/2>=Q(3,4),x<=-Q(1,2))
ask('joint bound',p*(k+e)<=p*k+p*d,e<=d,p>=0)
ask('blind guess',z.Or(p<=Q(1,2),1-p<=Q(1,2)),p>=0,p<=1)
ask('ambiguous capture',x!=y,x>t,y<t)
ask('packet supply',a+b<=e,a+b+c==e,c>=0)
ask('one hot',z.Or(z.And(a==0,b==1),z.And(a==1,b==0)),a+b==1,a*b==0)
ask('two-arm conservation',(1+x*x+2*w)/4+(1+x*x-2*w)/4+(1-x*x)/2==1)
ask('low preferred',1+x*x+2*w<1+x*x-2*w,w<0)
ask('full cofactor visibility',a*a+b*b==c*c+d*d,a==x*c+y*d,b==y*c-x*d,x*x+y*y==1)
ask('leakage',s<1,s==x*x+y*y,x*x+y*y+u*u+v*v==1,u*u+v*v>0)
ask('nonuniversal tensor sign',g*(g-h)<0,g>0,h>g)
ask('cumulative bound',a+b<=e*(x+y),a<=e*x,b<=e*y)
ask('preparation mixing',(p+(1-p))/2==Q(1,2))
ask('spatial slope calibration',(p*k)*(r/k)==p*r,k>0)
ask('pulse constraint',x*x+y*y>=2*x*y)
ask('cubic nonminimal',e==0,e*k==0,k>0)
ask('tag refinement',s<=e*p,s==a+b,a<=e*x,b<=e*y,p==x+y)
# Counterexamples and exact replay
case('Ricci changes signal',a==5,b==1,c==Q(1,4),a+4*c-2*(b+c)==Q(7,2))
case('different localization',g==2,h==1,2*g*(g-h)>0)
case('negative cross',g==2,h==-1,g*h<0)
case('blind tensor',a==5,b==1,k==3,a+2*k!=a,a+2*k-2*(b+k)==a-2*b)
case('same area different history',x==1,y==-1,x*x==y*y,x+y==0,2*x!=0)
case('dephased',x==0,y==Q(4,5),p==(1+x*y)/2,p<Q(3,4))
case('endpoint low',m==Q(1,2),p==Q(3,10),k==Q(7,20),m*k<=p,p<=k,k<Q(71,200))
case('endpoint high',m==Q(1,2),p==Q(3,10),k==Q(217,600),m*k<=p,p<=k,k>Q(71,200))
case('different next',x==Q(9,100),y==Q(16,25),x<Q(71,200),y>Q(71,200))
case('interior witness',x==1,y==Q(71,75),x-y>Q(2,1000))
case('unsigned loss',x==1,y==0,u==0,v==1,x+y==u+v,x!=u)
case('phase alias cycles',p==Q(1,4),s==Q(5,4),p+1==s)
case('unresolved gate',p==Q(1,2),1-p==p)
def values(name,*xs):return [models[name].eval(item).as_fraction() for item in xs]
A,B,C=values('Ricci changes signal',a,b,c)
assert A-2*B==3 and A+4*C-2*(B+C)==Fraction(7,2)
G,H=values('different localization',g,h)
assert 2*G*(G-H)==4
G,H=values('negative cross',g,h)
assert G*H==-2
A,B,K=values('blind tensor',a,b,k)
assert A+2*K-2*(B+K)==3

X,Y=values('same area different history',x,y)
assert X*X==Y*Y and X+Y!=2*X
V,P=values('dephased',x,p)
assert V==0 and P==Fraction(1,2)
for label,side in [('endpoint low',-1),('endpoint high',1)]:
    M,P,K=values(label,m,p,k)
    assert P<=K<=P/M and side*(K-Fraction(71,200))>0
X,Y=values('different next',x,y)
assert X<Fraction(71,200)<Y
X,Y=values('interior witness',x,y)
assert X-Y==Fraction(4,75)
X,Y,U,V=values('unsigned loss',x,y,u,v)
assert X+Y==U+V and X!=U
P,S=values('phase alias cycles',p,s)
assert P%1==S%1
P,=values('unresolved gate',p)
assert P==1-P
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
