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

# In force tests c = photon speed squared and j = momentum exchange.
# hiddenMix and large instead use c for the smallest eigenvalue.
ask('force',x==c,j!=0,(x-c)*j==0)
ask('centroid',x==c,u+v==0,x*u+c*v==0,u!=0)
ask('twoSigns',z.And(x==c,b==0),j!=0,(x-c)*j+b==0,(c-x)*j+b==0)
ask('bounded',z.And((x-c)*j<=e,(x-c)*j>=-e),e>=0,
    *[z.And(l+b<=e,l+b>=-e) for l in [(x-c)*j,(c-x)*j]])
ask('connected',x==y,x*u+c*(-u)==0,c*v+y*(-v)==0,u*v!=0)
ask('zeroMode',x*u+c*v==0,x==c,u+v==0)
ask('gauss',a+b+c==a,b==k*d,c==-k*d)
ask('matchedEnergy',sq(x+y)+sq(t)==sq(x-y)+sq(-t)+4*x*y)
ask('amplitudeOpt',2*h+m*sq(x)>=2*m*x*y,2*h==m*sq(y),m>0)
ask('diag',y==0,x==c,d==c,x+2*y+d==2*c)
ask('inverse11',(a*b-h*h)*s==b*c,a*s+h*t==c,h*s+b*t==0)
ask('inverse12',(a*b-h*h)*t==-h*c,a*s+h*t==c,h*s+b*t==0)
ask('inverse22',(a*b-h*h)*u==a*c,a*t+h*u==0,h*t+b*u==c)
ask('collective',1-(n-1)*g==Q(16,25),25*(n-1)*g==9)
ask('pairTest',g<=Q(2,25),n>=6,25*(n-1)*g==9)
ask('boundSpectrum',z.And(x>=c-2*e,x<=c+2*e),e>=0,sq(x-c)<=4*e*e)
case('decoupled',x==Q(16,25),c==1,u==0,v==0,x*u+c*v==0)
case('split',c==1,x==Q(16,25),u==1,v==-1,u+v==0,x*u+c*v!=0)
case('hiddenMix',x==1,d==1,25*y==9,x*d-y*y>0,c==x-y,c==Q(16,25))
case('large',n==4096,25*(n-1)*g==9,g<Q(1,10000),c==1-(n-1)*g)
# Background response
ask('closure',v*(r*w)==(r*v)*w)
ask('speed',25*s==16,(v+w)*s==v,(16-3*d)*v==16,(16-3*d)*w==9,d>0,d<=Q(1,4))
ask('positiveBias',z.And(v>=1,w>=0),(16-3*d)*v==16,(16-3*d)*w==9,d>0,d<=Q(1,4))
ask('stressBound',3*d*(1-d/4)<=d*(16-3*d)/5,d>=0,d<=Q(1,4))
case('unresolvedBias',d==Q(1,10**9),(16-3*d)*v==16,(16-3*d)*w==9,(v+w)*s==v,
     s==Q(16,25),e*(16-3*d)==3*d*(1-d/4),e>0,e<d)
case('stressMatch',p==Q(1,2),v==1,w==Q(9,16),v-p==p,s*(v+w)==v)
ask('slopeGuard',w<=Q(3,200),w*r-50000*r*r<=Q(1,10**9),r==Q(14,10**8))
ask('stressFlux',(x+t*y)*(y-t*x)+t*(x+t*y)*x-t*y*y==x*y)
ask('oblique',14*s==11,100*s+12*s==100-12)
ask('charged',(n+2)**2+2*(1-n)**2-3*n*n==6)
ask('mixed',(n+2)**2+2*(1-n)**2+2*g*((n+2)*(1-n)+(1-n)**2)-3*n*n==6+6*g*(1-n))
# Propagation and causal order. Delays in path units.
ask('lowerGuard',r>Q(959,1000),r>0,r*r>=Q(23,25))
ask('upperGuard',r<Q(26,25),r>0,r*r<=Q(27,25))
ask('BshortGuard',11+r*d<12*r,r>=Q(959,1000),d<=Q(2,5))
ask('AshortGuard',(11+d)*r<12,r>0,r<=Q(26,25),d<=Q(2,5))
ask('both',z.And(11<12*r,11*r<12),r>Q(11,12),r<Q(12,11))
ask('commonLatency',(x<y)==(x+d<y+d))
ask('half',z.Or(x<=Q(1,2),y<=Q(1,2)),x+y==1)
case('samePort',r==Q(4,5),x*r==11,y==12,x>y)
case('switch',x==2,y==0,d==0,11+x>12+y)
case('tie',x==1,y==0,11+x==12+y)
ask('parity',11-d+2*x<12+d+2*y,*[z.Or(i==0,i==1) for i in [d,x,y]],z.Or(x+y+d==0,x+y+d==2))
case('parityFail',*[z.Or(i==0,i==1) for i in [d,x,y]],z.Or(x+y+d==1,x+y+d==3),11-d+2*x>12+d+2*y)
# Exact nonlinear collision
ask('jacobian',1-p*p>=Q(9,10),p*p==k*k/40,k>=0,k<=2)
ask('inverse',(1-p)*(1+p)==1-p*p)
ask('energyShell',(1+p)**2-4*p==(1-p)**2)
ask('reciprocal',x*k*y==y*k*x)
ask('collisionGuard',3*k/4-d-y>=Q(1,10),k>=2,d<=1,y<=Q(2,5))
ask('critical',(3*k/4>1)==(k>Q(4,3)))
ask('coherentBias',3*k/4>1+e,k==2,e<=Q(2,5))
case('counterPulse',k==1,d==1,3*k/4-d<0)
case('threshold',k==Q(4,3),3*k/4==1)
# Assignment reversal with fixed differential latency, guide differential ±1
ask('reversalGuard',3*k/4>1,k>=0,3*k/4+x>1,3*k/4-x>1)
ask('noPureContact',z.BoolVal(False),k==0,3*k/4+x>1,3*k/4-x>1)
case('adaptiveContact',k==0,x==2,y==-2,3*k/4+x>1,3*k/4-y>1)
# Leading fronts vs physical integrated-energy triggers
ask('qGuard',3*k/4-1+3*e-d>0,k==2,e>=0,d<=Q(2,5))
ask('lateAbsorption',3*k/4+1-3<0,k==2)
ask('thresholdMimic',3*k/4-1+3*e>0,e==Q(1,8),k==1)
ask('weakGuard',3*k/4-1-d>0,k==2,d<=Q(2,5))
ask('clip',k*(h-Q(1,4))-1-d<0,k==2,h==Q(1,2),d>=-Q(2,5))
ask('energySplit',h+Q(1,4)+e==Q(5,4),e>=0,h==1-e)
ask('delayGuide',x+k*y==y+k*x+(k-1)*(y-x))
ask('adaptiveRival',u==v,u==2*(x-y),v==2*x-2*y)
# Replay the concrete models with independent rational constraints or data tables
def fv(name,var):
    a=models[name].eval(var)
    return Fraction(a.numerator_as_long(),a.denominator_as_long())
def table(file):
    with open(file+'.csv') as f:return list(csv.DictReader(f))
assert fv('decoupled',u)==fv('decoupled',v)==0
assert fv('split',x)-1==Fraction(table('force')[0]['normalized'])
assert fv('hiddenMix',c)==Fraction(table('flavor')[0]['lowest'])
assert fv('large',g)==-Fraction(table('flavor')[-1]['off_diagonal'])
assert fv('unresolvedBias',v)==Fraction(table('rolling')[-2]['derivative'])
assert fv('stressMatch',s)==Fraction(table('rolling')[-1]['speed_squared'])
for name,label in [('samePort','slow'),('switch','B-lag'),('tie','tie'),('parityFail','odd')]:
    dif=fv(name,x)-fv(name,y)
    if name=="parityFail":dif*=2  # hidden bits switch two length units
    if name!='samePort':dif-=1
    print("model margin check",name,-dif)
    assert any(row['case']==label and Fraction(row['response_margin'])==-dif for row in table('orders'))
for name in ['counterPulse','threshold']:
    assert any(Fraction(row['k'])==fv(name,k) and row['test']=='reciprocal' and Fraction(row['lead_of_stronger'])<=0 for row in table('collision'))
assert fv('adaptiveContact',x)==-fv('adaptiveContact',y)==2
assert any(row['k']=='0' and row['port_bias']=='energy' and row['rule']=='fixed' and row['win']=='4' for row in table('meter'))
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
