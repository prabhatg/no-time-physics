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

ask('heavy cycle',v<=e,2*v<=2*e)
ask('two cuts',t>=3,t+1==a+b+n,a>=1,b>=1,n>=2)
ask('two loop bridge',z.And(a==1,b==1,n==1),3==a+b+n,a>=1,b>=1,n>=1)
ask('homogeneous subtraction',t>=6,t+2==u+v,u>=4,v>=4)
ask('unique analytic part',x-y==a,k*x==k*a+b,k*y==b,k!=0)
case('set transfer to zero',k==0,k*x==0,k*y==0,x<y)
ask('path one',x==w*w,w>0,k==w,x*k*k==w**4)
ask('path two',x==1,w>0,k==w*w,x*k*k==w**4)
ask('path three',x*w*w==1,w>0,k==w**3,x*k*k==w**4)
ask('residue weight',r==8,-32-32+8*r==0)
ask('finite weight',r==8,96+64-20*r==0)
ask('summed Ward relation',x+y+8*u==0,x==96,y==64,u==-20)
ask('leg conversion',a+2*b==0,a==-32*(1-x)-96*x,b==16*(1-x)+48*x)
ask('hard sign',16*(1-x)>0,0<x,x<1)
ask('slope sign',-32*(1+2*x)*(n+1)<0,x>0,n>=1)
ask('threshold',d==4,2*g==d-4,g==0)
ask('trace identity',sq(x+y)-sq(x-y)==4*x*y)
ask('second pole origin',2*y==-x,x+2*y==0)
case('missing leg',x==Q(69,100),a==-32*(1-x),b==16*(1-x)+48*x,a+2*b!=0)
ask('weight budget',a+b+c>4,a>=2,b>=2,c>=1)
ask('saturated',z.And(a==2,b==2,c==0),a>=2,b>=2,c>=0,a+b+c==4)
ask('three-form kernel',n==2,n+18==20)
ask('diagonal terms absent',z.And(a==0,b==0),x!=0,y!=0,a*x*x==0,b*y*y==0)
ask('off diagonal sum',u==2*x,x==y,u==x+y)
ask('momentum identity',(k+x)*(k+y)+x*y==2*x*y-k*s,k+x+y+s==0)
ask('complex real',(k+x)*(k+y)- (r+u)*(r+v)+x*y-u*v==2*(x*y-u*v)-k*s+r*h,k+x+y+s==0,r+u+v+h==0)
ask('complex imag',(k+x)*(r+v)+(k+y)*(r+u)+x*v+u*y==2*(x*v+u*y)-k*h-r*s,k+x+y+s==0,r+u+v+h==0)
ask('soft limit',2*x*y==a,a==(k+x)*(k+y)+x*y,k==0)
ask('origin normalization',a+2*b==0,8*b==-2*2*a)
ask('two branches',z.Or(x==1,x==6),2*x*(7-x)==12)
ask('swap contrast',2*x*y-k*s==10,x==4,y==-1,k==3,s==-6)
case('higher derivative',x>0,x<Q(1,10000),a==-24*x,b==3,a*a>0)
case('lost phase sign',x*x==9,y*y==9,x!=y)
case('unseen tensor',u+v==8,u!=v,u>0,v>0)
case('hidden assignment',a==3,b==4,c==-6,d==-1,a+b+c+d==0,2*c*d==a*b,2*b*d!=a*c)
ask('error node',21*e+3*e*e<=Q(2103,10000),e>=0,e<=Q(1,100))
ask('error control',19*e+3*e*e<=Q(1903,10000),e>=0,e<=Q(1,100))
ask('robust reference',x<y,x<=Q(2103,10000)+u,y>=3-Q(1,100)-u,0<=u,u<=Q(39,100))
ask('robust swapped',x>y,x>=10-Q(1903,10000)-u,y<=9+Q(1,100)+u,0<=u,u<=Q(39,100))
case('efficiency reversal',x>0,x<1,100*x<81)
case('insufficient bound',x>Q(39,100),x<Q(1,2),10-Q(1903,10000)-x<9+Q(1,100)+x)
ask('branching ratio',181*x==100,81*x==100*(1-x))
ask('common efficiency',x>y,x==100*k,y==81*k,k>0)
ask('photon-only rescaling',a*s==b*k,k!=0,s!=0,a==k*x,b==s*x)

# Ratios in the dynamical gravity extension. c=1 fixes the GB unit.
ask('tide identity',3*s*s+(x-y)**2==2*(x*x+y*y+s*s),x+y+s==0)
ask('nonzero split',d>0,3*d==2*(x*x+y*y+s*s),x+y+s==0,z.Or(x!=0,y!=0))
ask('mix block trace',a==-2*b,a*s+2*b*s==0,s!=0)
ask('mix block determinant',12*c*c==a*a,3*(a*a*s*s+4*c*c*(x-y)**2)==2*a*a*(x*x+y*y+s*s),x+y+s==0,x!=y)
ask('symmetric block',a*b+b*(-a)==0)
ask('spectrum sign',z.Or(x==d,x==-d),x*x==d*d)
ask('equal multiplicity',x==4,x+y==8,x==y)
ask('trace free disjoint',x!=y,x+y==0,x*x>0)
ask('conversion',2*(x*y+y*s+s*x)==-(x*x+y*y+s*s),x+y+s==0)
ask('flux ratio',3*x==5*y,2*x==t,10*y==3*t)
ask('spin ceiling',j==1,j>=1,j+3<=4)
ask('scalar needs tensor',j+3>=6,j>=3,3>=j)
ask('scalar minimal',d>0,d*d==12,d>=0)
ask('scalar schur at zero trace',x*x>d,x!=0,x*(x*x-(1+3*g*g)*d)==0,g!=0,d>0)
ask('photon order',((a-b)**2-(a+b)**2)/2==-2*a*b)
ask('SU difference',n*(n-1)*(n-7)+5*n*(n-1)==n*(n-1)*(n-2))
ask('coupling cancellation',x+y==0,x==16,y==-16)
ask('projector correction',(a-n*x)*(d+8*n+a-8-x)-n*(8+x)**2==
    a*(d+8*n-8+a)-64*n-x*(n*d+(n+1)*(a+8*n)),n>=1)
case('CS sign invisible',a!=b,a*a==1,b*b==1)
case('unchanged GB different photon',a==1,b==0,c==0,s==1,x==2,y==-3)
case('singlet obstruction',x==1,y==-1,s==0,d==4,3*s*s!=d)
case('tidal order',x>0,y>0,x*x+y*y==1,x==Q(3,5))

ask('one biaxial sample',z.And(w==0,a==0),w>=0,r>s,a==w*s,a>=w*r)
ask('cubic interlacing',z.And(3*t-h>0,-3*t-h<0),t>0,h*h<9*t*t)
ask('minimal extra matter',x>0,3*x==2*y,y>0)
ask('axial gap',y>0,y==96*(x**3-6*s*s),x**3>6*s*s)
def vals(label,*args):return [models[label].eval(arg).as_fraction() for arg in args]
X,Y=vals('set transfer to zero',x,y);assert X!=Y and 0*X==0*Y
X,A,B=vals('missing leg',x,a,b);assert A+2*B==96*X>0
X,A=vals('higher derivative',x,a);assert 0<X and A==-24*X!=0
X,Y=vals('lost phase sign',x,y);assert X==-Y!=0
U,V=vals('unseen tensor',u,v);assert U+V==8 and U!=V
A,B,C,D=vals('hidden assignment',a,b,c,d);assert A+B+C+D==0 and 2*B*D-A*C==10 and 2*C*D==A*B
X,=vals('efficiency reversal',x);assert 0<100*X<81
X,=vals('insufficient bound',x);assert 2*X>Fraction(7997,10000)
A,B=vals('CS sign invisible',a,b);assert A==-B and A*A==1
A,B,C,S0,X,Y=vals('unchanged GB different photon',a,b,c,s,x,y)
assert 2*B!=-A and S0+X+Y==0 and C==0
X,Y,Z,D=vals('singlet obstruction',x,y,s,d);assert 3*Z*Z!=D==2*(X*X+Y*Y+Z*Z)
X,Y=vals('tidal order',x,y);assert (X-Y)**2-(X+Y)**2==-4*X*Y<0
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
