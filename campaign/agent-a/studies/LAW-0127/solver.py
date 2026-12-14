"""Exact algebra and countermodels. Each proof asks Z3 for a violation."""
from z3 import *
from collections import Counter
queries=[];ans=[];models={}
def ask(name,test,*hyps,find=False):
    solver=Solver()
    solver.set(timeout=12000)
    solver.add(*hyps,test if find else Not(test))
    queries.append('; '+name+'\n'+solver.sexpr()+'(check-sat)\n(reset)\n')
    result=str(solver.check())
    print(name,result,flush=True)
    ans.append(result)
    assert result==('sat' if find else 'unsat'),name
    if find:
        m=solver.model()
        models[name]=m
        print(' '.join(sorted(str(x)+'='+str(m[x]) for x in m)))
def case(name,*h):ask(name,BoolVal(True),*h,find=True)
x,y,a,b,c,d,t,u,v,w,p,q,k,r,s,f,g,l,h,z,n=Reals('x y a b c d t u v w p q k r s f g l h z n')
sq=lambda x:x*x
ask('rotation',sq(a*x-b*y)+sq(b*x+a*y)==(sq(a)+sq(b))*(sq(x)+sq(y)))
ask('Lagrange',sq(a*c+b*d)+sq(a*d-b*c)==(sq(a)+sq(b))*(sq(c)+sq(d)))
ask('idealContrast',sq(x*x-y*y)+sq(2*x*y)==sq(x*x+y*y))
ask('binaryVisibility',sq(a*c+b*d)+sq(a*a-c*c)<=1,a*a+b*b==1,c*c+d*d==1)
ask('sqrtDisk',And(v<=w,-w<=v),k*k+v*v<=1,k*k+w*w==1,w>=0)
ask('realOverlap',And(2*q*(1-q)*(1-w)<=r,r<=2*q*(1-q)*(1+w)),
    r==2*q*(1-q)*(1-v),v<=w,-v<=w,q>=0,q<=1)
ask('bound80',And(r>=Q(3,20),r<=Q(3,5)),25*sq(v)<=9,8*r==3*(1-v))
ask('matchedGap',sq(1+3*v)+12*k*k+3*sq(1-v)==16,v*v+k*k==1)
ask('feedbackGain',100*sq(1-2*r)==97,2*r==1-w,100*w*w==97)
ask('feedbackInterval',And(755<100000*r,100000*r<757),r>=0,r<=Q(1,2),100*sq(1-2*r)==97)
ask('angleIdentity',sq(a+b*c)+sq(b*d)==sq(a+b)-2*a*b*(1-c),sq(c)+sq(d)==1)
ask('unitGap',sq(x)+sq(y)==1-sq(t*k),x==s,y==t*v,s*s+t*t==1,v*v+k*k==1)
ask('weightedMin',sq(1-2*r)<=sq(a)+sq(b),sq(x)+sq(y)==1,1-2*r==a*x+b*y)
ask('varianceCert',sq(x-y)==sq(x)+sq(y)-2*x*y)
ask('meanEquality',x==y,sq(x)+sq(y)==2*sq(v),x+y==2*v)
# Exact positive calibration and affine prediction law.
cal=[4*v*v==2*v+1,v>0,25*c==9*v]
ask('ladder',And(291246<10**6*c,10**6*c<291247),*cal)
ask('score',And(558249<10**6*a,10**6*a<558250),*cal,a==Q(1,2)+c/5)
ask('port',And(572811<10**6*a,10**6*a<572812),*cal,a==Q(1,2)+c/4)
ask('detection',x==Q(1,2)+c*k/4,x==((1+c)/2*(1+k/2)+(1-c)/2*(1-k/2))/2)
ask('signalLimit',k*c<=c,c>=0,k<=1)
ask('reversal',x+y==1,x==Q(1,2)+k*c/4,y==Q(1,2)-k*c/4)
ask('readout',2*y-1==(1-2*h)*(2*x-1),y==h+(1-2*h)*x)
ask('partition',(1-x)*f+x*f+(1-y)*g+y*g==g+f)
ask('pooled',2*(f+g)*(x-Q(1,2))==c*f/2,(f+g)*x==f*(Q(1,2)+c/4)+g/2)
ask('constantBeatsCopy',Q(7,10)*g>c*f/2,c<=Q(3,10),f>0,4*g>=f)
ask('pooledBayes',f*(1+c/2)/2+g*Q(3,20)<(f+g)/2,7*g>5*c*f)
ask('minimumTail',p*f>=5*p/98,p>=0,98*f>=5)
ask('positiveTask',f*(x-y)>0,f>0,x>y)
# Correlations for U=AB and W=BD. Joint probabilities a,b,d,l.
joint=[a>=0,b>=0,d>=0,l>=0,a+b+d+l==1,a+b-d-l==c,2*(a+d-b-l)==1,x==a+l-b-d]
ask('Frechet',And(x>=c-Q(1,2),x<=c+Q(1,2)),*joint)
case('lower',*joint,c==Q(291,1000),x==c-Q(1,2))
case('upper',*joint,c==Q(291,1000),x==c+Q(1,2))
case('phase',x>=-1,x<=1,43*(1-Q(3,5)*x)==136*Q(3,20))
case('tag',u>=0,u<=1,17*u+8==25*Q(3,4))
ask('reversalByTag',a<Q(46,100),*cal,a==Q(1,2)-Q(7,125)*v)
ask('tagMarginal',17*(2*u-1)-8==-Q(7,2),68*u==43)
ask('rivalLeak',Q(43,136)*(1-Q(3,5)*Q(113,129))==Q(3,20))
ask('reuse',x==Q(29,40),x==(Q(3,5)+Q(17,20))/2)
ask('reuseBias',2*y-1==Q(7,10)*(2*q-1),y==Q(3,20)+Q(7,10)*q)
ask('recoil',x+y==0,x==s,y==-s)
ask('ports',f+d==1,f==1-d)
case('twoRoutes',a+b==1,c+d==1,a+c==1,b+d==1,a==0,b==1,c==1,d==0)
case('directRoute',a+b==1,c+d==1,a+c==1,b+d==1,a==1,b==0,c==0,d==1)
case('falseReceipt',f==0,g==1,f+g>0)
i,j,o,m=Ints('i j o m')
ask('capacity',j>=1,i+j==2,i<=1)
ask('cut',i==m-1,i<m,j>=m,j<=i+1)
case('swap',i+j+o==2,o==1,i==0,j==1)
ask('collision',Not(And(i==1,j==1,i+j<=o)),o==1)
ask('radiusNull',z==0,z==s*(1-1))
ask('feedbackPop',x<y,x==Q(1,2)+c*w/4,y==Q(1,2)+c/4,c>0,w<1)
# Replay finite witnesses and their physical interpretation.
import csv
def rows(file):
    with open(file+'.csv') as fl:return list(csv.DictReader(fl))
def value(key,t):return float(models[key][t].as_fraction())
for key in ('lower','upper'):
    probs=[value(key,t) for t in (a,b,d,l)]
    A=B=D=AB=BD=AD=0
    for (U,W),pr in zip([(1,1),(1,-1),(-1,1),(-1,-1)],probs):
        for b0 in (-1,1):
            a0,d0=U*b0,W*b0
            A+=pr*a0/2;B+=pr*b0/2;D+=pr*d0/2
            AB+=pr*a0*b0/2;BD+=pr*b0*d0/2;AD+=pr*a0*d0/2
    assert max(map(abs,[A,B,D,AB-.291,BD-.5,AD-value(key,x)]))<1e-10
assert value('phase',x)==113/129 and value('tag',u)==43/68
R=rows('rivals')
assert abs(float(R[5]['dump'])-.15)<1e-9 and float(R[4]['AM'])<.46
for key in ('directRoute','twoRoutes'):
    aa,bb,cc,dd=[value(key,t) for t in (a,b,c,d)]
    assert (aa+bb,cc+dd,aa+cc,bb+dd)==(1,1,1,1)
assert value('falseReceipt',g)==1 and models['swap'][j].as_long()==1
print(Counter(ans))
open('queries.smt2','w').writelines(queries)
open('expected.log','w').writelines(x+'\n' for x in ans)
