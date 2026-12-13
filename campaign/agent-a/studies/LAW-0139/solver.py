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
def red(b,h):return b+k+c+h+2*r
ask('scalar invariant',red(x,h)-red(y,j)==x-y+h-j)
ask('only differential eta',(red(x,h)-red(y,j)==x-y)==(h==j))
ask('field redefinition',red(x+s,h-s)==red(x,h))
ask('old phase',a+2*k+4*c+4*r-2*red(x,h)==a-2*x+2*(c-h))
ask('M and L elimination',x*y==2*w*b*p,x*t==4*w*m*b,2*m*y==t*p,m>0,t>0)
ask('common tensor',x+k-(y+k)==x-y)
case('eta flips',x==14,y==16,h>0,h<=4,j==0,x+h>y+j)
case('indirect mixing',p>0,g!=0,d!=0,(p*g)*(p*d)!=0)
case('mixed principal symbol',x==14,y==16,s!=0,s*s<x*y)
ask('offdiag shifts eigenvalue',(x-x)*(y-x)-s*s!=0,s!=0)
ask('center constraint',z.And(a==-b,c==-b),a+b==0,c+b==0)
ask('relative identity',n*(x-y)==n*(2*d-6)-(n+1)*s,
    n*y==(n+1)*(4*d*n+s),x==4*d*n+6*(d-1))
ask('local and mobile disagree',n*(x-y)==-2*n,n*y==(n+1)*8*n,x==8*n+6)
ask('mobile unique',y==8*(n+1),n*y==(n+1)*8*n,n>0)
ask('star mass norm',n*n+n==n*(n+1))
ask('probe purity impossible',8*(0-1)*n!=0,n>=1)
ask('loss identity',sq(1+n*x)+sq(n*y)+n*(sq(1-x)+sq(y))==sq(n+1),sq(x)+sq(y)==1)
ask('leak ceiling',4*n<=sq(n+1))
ask('leak complete',n==1,4*n==sq(n+1))
ask('projected zero',z.And(n==1,x==-1,y==0),1+n*x==0,n*y==0,sq(x)+sq(y)==1,n>0)
ask('small error preserves sign',-2+x-y<0,x-y<2)
ask('conditional E6 zero',d==3,4*d*n+6*(d-1)==4*d*(n+1))
case('contact flips',n==4,x==8*n+6,y==8*(n+1)+s,s>=-4,s<=4,y>0,y<x)
case('E6 rival',d==3,n==2,x==4*d*n+6*(d-1),n*y==(n+1)*(4*d*n+s),s>0,s<=1,x<y)
case('positive anomaly zero split',x==4,x>0,y==x)
case('normalization risk',n==64,x==8*n+6,y==8*(n+1),u>0,u<Q(1,100),x*(1+u)>y)
# only forward projections use the independent-weight criterion
term=lambda x,y:x*x*(x*x-y*y)
ask('per species',z.Or(x==0,x==y,x==-y),term(x,y)==0)
ask('vary one multiplicity',z.And(x==0,y==0),x+y==0,2*x+y==0)
case('correlated weights',x==1,y==2,u==2,v==1,w==4,k==1,w*term(x,y)+k*term(u,v)==0)
case('offdiagonal charge',x==1,y==1,term(x,y)==0,x*y!=0)
ask('rank one no pair',s==0,x*x==s,y*y==s,x*y==0)
full=lambda r:2*d*r*r+4*(d-1)*r
ask('anomaly',full(n+1)-full(n)-2==4*d*n+6*(d-1))
ask('deficit',6*(d-1)*(2-p)==6*p,d*(2-p)==2)
ask('positive flow',4*d*n+6*(d-1)>0,n>=0,d>1)
ask('short hyper factor',b==8*(n+1),n>0,b*n==4*2*n*(n+1))
ask('leading equality',x==y,2*r*x==1,2*r*y==1,r>0)
ask('Weyl source',h==-b,4*b==-8*u,h==2*u)
ask('rank one source',x-y==-6,x==-6,y==0)
ask('relative source',x-y==2,x==-(8*n+6),y==-8*(n+1))
ask('zero mode divergence',y>w,2*x*x*y==1,x>0,w>=0,2*w*x*x<1)
case('unequal profiles',x==1,y>0,y<1,x!=y)
case('finite contact ambiguity',x==14,y==16,b>0,b<1,y-b>x)
for name,D in zip('H0 H1 H2 D4 E6 E7 E8'.split(),[Q(6,5),Q(4,3),Q(3,2),2,3,4,6]):
    ask(name+' residual',full(n+1)-full(n)-2-4*d*n==6*(D-1),d==D)
def vals(label,*args):return [models[label].eval(arg).as_fraction() for arg in args]
X,Y,H,J=vals('eta flips',x,y,h,j)
assert X<Y and X+H>Y+J
P,G,D=vals('indirect mixing',p,g,d)
assert P*P*G*D!=0
X,Y,S=vals('mixed principal symbol',x,y,s)
assert X*Y-S*S>0 and S!=0
for label in ('contact flips','E6 rival'):
    N,X,Y,S=vals(label,n,x,y,s)
    if label=='contact flips':assert X>Y==8*(N+1)+S>0
    else:assert X<Y==(N+1)*(12*N+S)/N
X,Y=vals('positive anomaly zero split',x,y)
assert X==Y>0
X,Y,U=vals('normalization risk',x,y,u)
assert Y>X and X*(1+U)>Y
X,Y,U,V,W,K=vals('correlated weights',x,y,u,v,w,k)
assert W*term(X,Y)==-K*term(U,V)!=0
X,Y=vals('offdiagonal charge',x,y)
assert X*Y!=0 and term(X,Y)==0 and X*X*Y*Y-(X*Y)**2==0
X,Y=vals('unequal profiles',x,y)
assert 0<Y<X
X,Y,B=vals('finite contact ambiguity',x,y,b)
assert X<Y-B<Y
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
