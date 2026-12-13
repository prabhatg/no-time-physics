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

q=z.Real('q')
origin=[a==8*n+6,s==-16*(n+1)+d,s+2*b==0]
ask('slope',2*(a-b)==d-4,*origin)
ask('negative', (a<b)==(d<4),*origin)
ask('residual ignores sign',s+2*b==0,s+2*b+t*c==0,t*c==0)
ask('singular correction',2*(a-b)==d-4+x,*origin[:2],s+2*b+x==0)
case('same protected value',a==14,s+2*b==0,b==12)
case('IR remnant',s==-32,s+2*b+x==0,x>4,x<8)
case('different metric',n==1,a==14,b==8*(1+1/x),x>1,a>b)
ask('recoil',b==8*(n+1),n>0,b*n==(n+1)*x,x==8*n)
ask('local',a-x==6,a==8*n+6,x==8*n)
ask('relative',n*x+(-1)*n*y==(n+1)*n*v*(n+1),x==n*v*(n+1),y==v*(-1-n))
ask('rank1',x*w==y*y,x+y==0,y+w==0)
ask('Ricci',a+x*(-a)/2-b-x*(-b)/2==(a-b)*(1-x/2))
ask('Jordan',-2+x-(8*n+6)*x/6==-2-4*n*x/3)
ask('long weight',sq(1+p*q)==2*(1+p*q),p*p==1,q*q==1)
ask('twist', (1+p*q)*x+(1-p*q)*y==x+y+p*q*(x-y))
ask('packet count',2*n*8==4*(4*n)*2/2)
ask('pole',w==8,16+16-4*w==0)
ask('hard origin',-24*x-24*x+6*8*x==0)
ask('kinetic conversion',-32*(1-x)-96*x==-32*(1+2*x))
ask('hard sign',-32*(1-x)<0,x>0,x<1)
ask('total sign',-32*(1+2*x)<0,x>0)
ask('color separation',(n+1)*(k+(n-1)*p)==n*k+k+(n*n-1)*p)
ask('extract',2*y-3*x==6*p,x==2*k,y==3*(k+p))
ask('color ratio',2*y==3*x,x==2*k,y==3*(k+p),p==0)
case('rank extrapolation',x==-2,y==-3,x==2*k,y==3*(k+p),w==4*(k+2*p+2*u),w>0)
ask('master',x==y,r*x==r*y,r!=0)
ask('harmonic factor',2*n*x<(n+1)*h,n>=2,h>=Q(3,2),x<Q(7,10))
ask('first term',2*x<2*h,h==1,x<1)
ask('weighted mean',x/(n+1)-x==-n*x/(n+1),n>=1)
# two-state determinant and signs, h = disk + (N-1) * v
ask('shifted determinant',(d+n*v+a-d-n*v)*(d+n*v+a-v)-n*v*v==a*(d+(n-1)*v+a)-n*v*v)
ask('zero identity',a*(d+8*(n-1)+a)-64*n==a*d-(8-a)*(a+8*n))
ask('root sign',(a>x)==((a-x)*(a-y)>0),a>y)
ask('avoided crossing',h*h+4*n*v*v>0,n>=1,v>0)
ask('upper branch',s>h,s*s==h*h+4*n*v*v,s>=0,n>=1,v>0)
ask('stable evaluation',(s-h)*(s+h)==4*n*v*v,s*s==h*h+4*n*v*v)
ask('loop only',sq(8*(n-1))+256*n==sq(8*(n+1)))
ask('loop negative',a-8<0,2<a,a<6)
ask('threshold positive',(8-a)*(a+8*n)>0,2<a,a<6,n>=1)
ask('elasticity',a*(8-a)>=12,2<=a,a<=6)
ask('threshold slope',8*x<2*a*(8-a),2<=a,a<=6,0<x,x<3)
ask('asymptotic',6*d==2*(6+8*n),3*d==6+8*n)
case('projector fails',n==1,a==6,d>4,d<5,a-8+d/2>0,a*(d+a)-64<0)
case('disk reversal',a==5,n==2,d>=0,a-8<0,a*(d+8+a)-128>0)
case('finite perturbation',a==6,d==Q(14,3),a*(d+a)==64,j>0,j<Q(1,1000),(a-j)*(d+a-j)<64,(a+j)*(d+a+j)>64)
def vals(label,*args):return [models[label].eval(arg).as_fraction() for arg in args]
A,S,B=vals('same protected value',a,s,b);assert A-B==2 and S==-2*B
B,X=vals('IR remnant',b,x);assert B<14 and 2*B==32-X
X,B=vals('different metric',x,b);assert 8*(1+1/X)==B<14
K,P,U,W=vals('rank extrapolation',k,p,u,w);assert K==-1 and P==0 and W==4*(K+2*U)>0
D,=vals('projector fails',d);assert D/2>2 and 6*(D+6)<64
D,=vals('disk reversal',d);assert 5*(D+13)>128
D,J=vals('finite perturbation',d,j);assert (6-J)*(D+6-J)<64<(6+J)*(D+6+J)
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
