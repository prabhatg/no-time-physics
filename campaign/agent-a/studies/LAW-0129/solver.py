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
ask('P3',2+(x-2)*x-1==sq(x-1))
ask('P4',2+(x-2)*sq(x-1)-x==x*sq(x-2))
ask('chordLower',z.And(sq(x-1)>=0,sq(x-1)<=1+2*x),x>=0,x<=4)
ask('variance',a*sq(x-1)+(1-a)*sq(y-1)-sq(a*x+(1-a)*y-1)==a*(1-a)*sq(x-y))
ask('pairMixture',u>=sq(r-1),u==a*sq(x-1)+(1-a)*sq(y-1),r==a*x+(1-a)*y,a>=0,a<=1)
ask('saturate',u==9,u>=sq(r-1),u<=1+2*r,r==4)
ask('cyclic128',z.BoolVal(False),r==4,u==4,u>=sq(r-1))
ask('nonlinear128',z.BoolVal(False),r==1,u==21,u<=1+2*r)
ask('tight2',z.And(u-r>=Q(49501,10000),u-r<=Q(499,100)),r==Q(399,100),u>=sq(r-1),u<=1+2*r)
ask('lo4',w>=Q(1,2),r==2,u==2,r*w>=sq(u-1))
ask('hi4',w<=Q(7,2),r==2,u==2,m==u+2*r-1,(4-r)*(4*r-w)>=sq(4*r-m))
ask('upperFactor',(4-x)*x*x==4*x-x*sq(x-2))
case('momentLow',a==Q(1,5),x==0,y==Q(5,2),r==a*x+(1-a)*y,u==a*sq(x-1)+(1-a)*sq(y-1),w==a*x*sq(x-2)+(1-a)*y*sq(y-2))
case('momentHigh',a==Q(4,5),x==Q(3,2),y==4,r==a*x+(1-a)*y,u==a*sq(x-1)+(1-a)*sq(y-1),w==a*x*sq(x-2)+(1-a)*y*sq(y-2))
ask('chordAverage',sq(1-x)<=2*(1-x),x>=-1,x<=1)
ask('secondDifference',d+2*a-3*b==2*(c-2*b+a)+(d-2*c+b))
ask('loopEnvelope',z.And(y>=-6,y<=6),y==4*a+2*b,a>=-1,a<=1,b>=-1,b<=1)
ask('loopError',6-(4*a+2*b)<=d*(2*x+y),2*(1-a)<=d*x,2*(1-b)<=d*y)
ask('short',sq(n+1)-n*n==2*n+1)
ask('long',2*sq(n-1)-2*n*n==2-4*n)
ask('final',sq(n+2)-sq(n+1)==2*n+3)
ask('total',sq(n+2)+2*sq(1-n)-3*n*n==6)
ask('uniform',sq(m+n)-2*m*n-n*n==m*m)
ask('mixed',(m+n)*(-n)+n*n==-m*n)
ask('mixedGap',sq(n+2)+2*sq(1-n)+3*g*(1-n)-3*n*n==6+3*g*(1-n))
ask('covariance',sq(m+n)+2*n*n-2*(b+c)*(m+n)*n+2*d*n*n==m*m+2*(1-d)*m*n+3*n*n,b+c==d)
ask('odd',p==4*(1-d),p==(1+2*(1-d)+3)-(1-2*(1-d)+3))
ask('detBound',sq(1-d)<3,3-sq(1-d)>0)
ask('attain',1+2*(d/2)*(d/2)*d-sq(d/2)-sq(d/2)-sq(d)==(1-d)*(1+d-sq(d)/2))
ask('calibrated',6+6*d*(1-n)==6,4*(1-d)==4)
case('joint',b==Q(1,4),c==0,d==b+c,g==6+6*d,g!=6)
case('gated',a==Q(1,2),n==0,r==6+a*(2+n)*(1-n),r!=6)
ask('chordSum',sq(x+y)-sq(x)==sq(y)+2*x*y)
ask('orthogonal',w==a,w==a+2*b,b==0)
ask('force',6*(1+x+x*x/2)-6*(1-x+x*x/2)==12*x)
ask('trap',x*x/2+6*(1+x+x*x/2)==7*sq(x+Q(6,7))/2+Q(24,7))
ask('sourcePhase',x==0,x==-6*t+4*Q(3,2)*t)
ask('balance',p==0,p==-u-v+h,h==u+v)
ask('detStress',(a*x+c*y)*(c*u+b*v)-(a*u+c*v)*(c*x+b*y)==(a*b-c*c)*(x*v-u*y))
ask('BIstress',(1+2*x)*(1+2*y)-s*s==1+2*x+2*y+4*x*y-s*s)
ask('reciprocal',a*b==1,a*b-c*c==1,c==0)
ask('speed',d==0,b>0,x>0,b-2*x*d==b)
ask('causal',z.And(d>=0,2*x*d<=b),x>0,b>0,b-2*x*d>=0,b-2*x*d<=b)
ask('mixedRival',a*b-c*c==1,a==1,b==1+4*g*g*s*s,c==-2*g*s)
case('secondMode',x==2,g==Q(1,40),u==1-4*g*x,u>0,u<1)
ask('inverse',z.And(x==0,y==0),e*e+b*b>0,e*x+b*y==0,b*x-e*y==0)
ask('basis1',a==0,e*e+b*b>0,e*a+b*h==0,b*a-e*h==0)
ask('basis2',c==0,e*e+b*b>0,e*h+b*c==0,b*h-e*c==0)
ask('fullCone',z.And(a==0,h==0,c==0),e*e+b*b>0,
    e*(e*a+b*h)+b*(e*h+b*c)==0,b*(e*a+b*h)-e*(e*h+b*c)==0,
    e*(b*a-e*h)+b*(b*h-e*c)==0,b*(b*a-e*h)-e*(b*h-e*c)==0)
i,l,o=z.Ints('i l o')
ask('spinStep',(i+1)*(i+2)*(i+3)-i*(i+1)*(i+2)==3*(i+1)*(i+2))
ask('convexWork',i*i>=i)
ask('twoRef',6*i==9*l,i==3,l==2)
case('signWrap',i==3,o==i-5,l==o*o,l==4)
case('contact',a==Q(1,8),x==6+a,x!=6)
def val(key,sym):
    v=models[key][sym]
    return v.as_long() if z.is_int_value(v) else v.as_fraction()
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
laws=read('laws')
for key in ('momentLow','momentHigh'):
    row=next(i for i in laws if i['law']=='jump'+key[6:])
    assert all(float(row[col])==float(val(key,var)) for var,col in [(r,'f2'),(u,'f3'),(w,'f4')])
assert any(float(i['gap'])==val('joint',g) for i in read('covariance'))
assert any(i['case']=='gated' and i['n']=='0' and float(i['gap'])==val('gated',r) for i in read('work'))
assert any(i['model']=='gamma' and i['x']=='2.0' and abs(float(i['v2sq'])-float(val('secondMode',u)))<1e-12 for i in read('cone'))
assert any(i['law']=='cyclic128' and i['unit']=='3' and i['sign']=='1' and int(i['fluxAtHighStep'])==val('signWrap',o) for i in read('ledger'))
assert any(float(i['offset'])==val('contact',a) for i in read('closed'))
print(Counter(statuses))
open('queries.smt2','w').writelines(queries)
open('expected.log','w').writelines(r+'\n' for r in statuses)
