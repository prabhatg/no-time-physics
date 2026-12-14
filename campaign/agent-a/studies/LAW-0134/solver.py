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

q=z.Real("q")
# Principal determinant and rank obstruction, no premise of numerical fitting.
ask('rank-update',(1+t*c+t*t*n*a)*(1-t*b)-(-t*a)*(t*d+t*t*n*b)
    ==1+t*(c-b)+t*t*(a*(n+d)-b*c))
ask('sqrt-symbol',4*(a*(d+n)-b*c)-(c-b)**2==4*a*(d+n)-(c+b)**2)
ask('gauge-ray',x*y==0,x==0)
ask('only-gauge',b*c==a*d,x!=0,x*a==y*c,x*b==y*d)
ask('null-constraint',a==0,x!=0,a*x==0)
ask('euclidean',x*x+y*y+u*u+v*v>0,z.Or(x!=0,y!=0,u!=0,v!=0))
ask('magnetic-causality',z.And(x>0,x<=1),x*(1+b*b)==1)
ask('different-spinor',x!=1,x*(1+b*b)==1,b!=0)
ask('singular',x==0,x==1-e*e,e==1)
ask('quartic-match',c==Q(3,8),4*(c+Q(1,2))==7*Q(1,2))
ask('loop-cannot-cancel',4*a+g!=7*a+g,a>0)
ask('parallel-slower',x<y,x*(d+u*a)==1,y*d==1,a>0,u>0,d>=1)
ask('rank-two-blind',z.And(w*p**4==0,4*w*p**3==0,12*w*p**2==0),p==0)
# Hessian correction, search with free positive coupling, require a material split.
e0=Q(3,5);b0=Q(3,4);v0=Q(256,625)
R=12*e0**2*b0**2*w
shift=(v0-R*e0**2)==x*(1+R*v0*b0**2)
case('hidden-rank-rival',w>0,w<Q(1,10),shift,x>0,x<v0-Q(1,50))
ask('fixed-witness',x==Q(2335,6394),shift,w==Q(10,243))
ask('mixed-causal',z.And(0<x,x<v0),shift,w>0,w<=Q(1,10))
case('coefficient-rival',a==Q(1,2),4*b==7*a,b>a)
case('minimal-g',b==Q(3,4),x*(1+b**2)==1,x!=1)
# Relational clock ratios
ask('fixed-rod-slows',x<1,x*x*d==1,d>1,x>0)
ask('fixed-mass-shifts',x<1,x**4*d==1,d>1,x>0)
case('common-cone-shift',d==Q(25,16),x*x*d==1,x>0,x<1)
case('constant-ratio-wrong-reason',d==Q(25,16),x*x*d==1,x>0,y==x,y!=1)
for n0 in [1,2,3,4,8,16]:
    j=str(n0)
    cond=[x*x*n0*n0*4224**2==n0*n0*4224**2+130**2,x>0]
    ask('positive-drift-'+j,x>1,*cond)
    ask('ratio-symmetry-'+j,x==y,*cond,y*y*n0*n0*4224**2==n0*n0*4224**2+(-130)**2,y>0)
    ask('drift-bound-'+j,1056*n0*(x-1)<=Q(1,2),*cond)
    if n0<=2:
        target=Q(1,2*n0)
        ask('guard-'+j,z.And(1056*n0*(x-1)>target-Q(1,10000),1056*n0*(x-1)<target+Q(1,10000)),*cond)
ask('count-guard',z.Abs(x-y)<=Q(1,32),z.Abs(x-y)<=Q(1,128)+Q(1,128)+Q(1,64))
ask('separation',z.Abs(x)>Q(1,32),z.Abs(x-Q(1,2))<=Q(1,32))
case('hidden-loss',x==Q(1,2),y==x-1,y<0)
# Packet crossing and constitutive challenges
ask('regular-branch',z.And(1-p*q>0,1+p*q-2*t>0),p>=0,q>=0,p*q<1,t*t<=p*q)
ask('optical-identity',(p+q+2*p*q)*(p+q-2*p*q)-(q-p)**2==4*p*q*(1-p*q))
ask('trace-area',x==2*p*q,x==4*p*q/2)
ask('second-pass',z.And(a+(b-a)+(a-b)==a,b+(a-b)+(b-a)==b))
ask('absolute-meter',2*(a+b)>0,a>0,b>0)
case('equal-delay',a>0,b>0,2*(a-b)==0,a+b>0)
case('tiny',a>0,a<Q(1,1000),a*a<1)
for j0 in [1,2,4]:
    for k0 in [1,2,4]:
        pp=Q(1,j0*4);qq=Q(1,k0*4)
        ask('packet-'+str(j0)+'-'+str(k0),z.And(y>=0,y<=x,x-y==x*y-u*u),x*(1-pp*qq)==pp+qq+2*pp*qq,y*(1-pp*qq)==pp+qq-2*pp*qq,u*(1-pp*qq)==qq-pp)
ask('one-invariant',x-y+2*m*a+2*b==0,x==2*c*d-b,y==-x,m*a==-2*c*d)
ask('flat-residual',x-y+2*m*a+2*b==-8*b,x==-b,y==b,m*a==-4*b)
ask('induced-residual',x-y+2*m*a+2*b==-Q(26,3)*b,x==-2*b,y==Q(2,3)*b,m*a==-4*b)
case('pure-B-misses-P',p==0,w>0,t==w*p*p,t==0)
# Exact rational replay of SAT witnesses, also check physically distinct outputs.
def get(name,*args):
    return tuple(models[name].eval(v).as_fraction() for v in args)
l,r0=get('hidden-rank-rival',w,x)
E=Fraction(3,5);B=Fraction(3,4);V=Fraction(256,625);A=12*l*E**2*B**2
assert r0==(V-A*E**2)/(1+A*V*B**2) and 0<r0<V-Fraction(1,50)
assert get('coefficient-rival',a,b)==(Fraction(1,2),Fraction(7,8))
assert get('minimal-g',x)==(Fraction(16,25),)
assert get('common-cone-shift',x)==(Fraction(4,5),)
assert get('constant-ratio-wrong-reason',x,y)==(Fraction(4,5),)*2
assert get('hidden-loss',x,y)==(Fraction(1,2),-Fraction(1,2))
a1,b1=get('equal-delay',a,b)
assert a1==b1 and a1+b1>0
assert 0<get('tiny',a)[0]<Fraction(1,1000)
assert get('pure-B-misses-P',p,t)==(0,0)
print("replayed",len(models),"witnesses")
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
