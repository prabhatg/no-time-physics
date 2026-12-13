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

# Axis, mixed symbol and rectangular uniqueness
ask('speedProduct',u*v==a*a,u*t==a,a*t==v)
ask('symbolOff',2*h+j==0,c*x*y*(2*h+j)==0,c!=0,x>0,y>0)
ask('axisProduct',r*g+p*h==0,a!=0,(p+2*a*r)*g==p*p,2*a*h==g-p)
ask('axisODE',2*a*r*k==p*p*p-p*k,p*g==k,(p+2*a*r)*g==p*p)
ask('inverseSlope',x*y==y-1,y*(1-x)==1)
ask('ODEconstant',2*a*h==p*(4*p*p-1),p*g==Q(1,4),(p+2*a*h)*g==p*p)
ask('mixedBound',m<=e+d,a>0,b>0,x<=b*m+a*e,y<=a*m+b*e,2*(a+b)*m<=x+y+(a+b)*d)
ask('contract',m==0,m>=0,2*m<=m)
ask('symmetricRoot',x==y,x>0,y>0,x*x==y*y)
ask('sliceScale',k==c,x>0,2*y==x*k,2*y==x*c)
ask('sliceExtension',1-k*(a+b)==x*y,1-k*a==x,k*b==x*(1-y))
ask('freeLimit',2*r==a+b,2*r==a+b-k*a*b,k==0)
ask('polarization',y==0,x+2*y+d==2*c,x==c,d==c)
ask('characteristic',w==Q(1,4),w*(1+2*b)==1-2*a,a==Q(1,4),b==Q(1,2))
ask('determinantSplit',z.Or(x==Q(1,4),x==Q(4,25)),(25*x-6)*(6*x-1)*2-x==0)
ask('rank4Split',z.Or(x==Q(1,4),x==Q(4,25)),(4*x-1)**3*(25*x-4)==0)
ask('spectator',r==Q(2,9),r*2==Q(64,9)*Q(1,16))
case('mixedRival',x==Q(4,25),(25*x-6)*(6*x-1)*2-x==0,x!=Q(1,4))
case('rankFour',k==2,x==Q(4,25),(4*x-1)**3*(25*x-4)==0,y==Q(64,9))
case('negativeBranch',k==-1,a==Q(1,4),t==1-k*a,t>1)
# stress and exact reciprocal geometry
ask('strictJac',1-4*x*y>=Q(15,16),x>=0,y>=0,x<=Q(1,8),y<=Q(1,8))
ask('traceFlow',(x+y+2*k*x*y)*(x+y-2*k*x*y)-(y-x)**2==4*x*y*(1-k*k*x*y))
ask('area',4*k*x*y==2*(2*k*x*y))
ask('traceNonnegative',x+y>=2*k*x*y,k>=0,x>=0,y>=0,k*k*x*y<1)
ask('sameFlux',z.And(x==Q(1,3),y==Q(1,5)),15*x==5,15*y==3)
ask('traceMargin',x-y>Q(1,10),x>=Q(1,3)-Q(1,100),y<=Q(1,5)+Q(1,100))
ask('freeMargin',x-y<Q(1,10),x<=p+Q(1,100),y>=p-Q(1,100))
ask('areaLow',x==Q(27,8),x==4*Q(3,4)*Q(9,8))
ask('areaHigh',x==Q(27,4),x==4*Q(3,2)*Q(9,8))
ask('compose',k*(x+y)==k*x+k*y)
ask('reciprocal',x*(k*y)==y*(k*x))
ask('budget',z.And(x+e==1,(x+Q(13,8))*Q(7,8)+(x+Q(13,8))/8+Q(9,64)+e==Q(177,64)),e==1-x)
case('overlap',x==1,y==-1,sq(x+y)==0,x*x+y*y==2)
# observer
G=Q(1,4)
ask('high',x+Q(9,4)+j<y+3,x-y<=G,j<=G)
ask('low',y+Q(3,2)<x+Q(9,4)+j,x-y>=-G,j>=-G)
ask('tapLatency',x==Q(8,7),x*Q(7,64)==Q(1,8))
ask('reference',x==1,x*Q(1,64)==Q(1,64))
ask('thresholdFits',x>=Q(1,8),x==Q(7,8)*y,y>=G)
ask('halfRead',x+2<y+Q(9,2),x-y<=1)
ask('wholeRead',x+4<y+9,x-y<=1)
ask('lagCommon',(x<y)==(x+j<y+j))
ask('flip',z.And(u<0,v>0),u==-Q(3,4)+x,v==Q(3,4)+x,x>=-G,x<=G)
ask('freedom',z.Or(x<=Q(1,2),y<=Q(1,2)),x+y==1)
case('tie',x==G,y==0,j==Q(1,2),x+Q(9,4)+j==y+3)
case('separate',t==1,t<Q(9,4)-G)
case('upperThreshold',x==Q(1,4),y==0,t==1,x+Q(9,4)+t>y+3)
# four-way parity and matched triple marginals
def bit(x):return z.Or(x==0,x==1)
def odd(a,b):return a+b-2*a*b
bits=[bit(w) for w in [h,d,x,y]]
margin=(2*h-1)*(3*(2*h-1)+1-2*d+3*(y-x))
ask('evenCorrect',margin>0,*bits,z.Or(h+d+x+y==0,h+d+x+y==2,h+d+x+y==4))
ask('wrongIff',(margin<0)==z.And(h==d,x==h,y==1-h),*bits)
ask('noParityTie',margin!=0,*bits)
ask('oneCompletion',x==y,*bits,odd(odd(h,d),x)==odd(odd(h,d),y))
case('hiddenFailure',*bits,margin<0,h==1)
# local stress witness and causal rivals
ask('relay',t-(s-x)==b,t==x+r+a,s-a==2*x+r-b)
ask('reachable',d+4+g+2+4<28,d<=G,g<=3)
ask('limited',s<x+r+a+x,b>0,s-a==2*x+r-b)
ask('positiveSlope',1-k*k*x*y>=1-k*x,k>=0,x>=0,y>=0,k*y<=1)
off=[x>=-Q(1,2),x<=Q(19,6)]
def clip(w):
    q=z.If(9-x<=w,9-x,w)-z.If(x>=0,0,-x)
    return z.If(q<=0,0,q)
ask('probeRange',z.And(x>=-Q(1,2),x<=Q(19,6)),3*x==4*(g-1)+4*d-8*y,g>=1,g<=3,d>=-G,d<=G,y>=-Q(1,16),y<=Q(1,16))
ask('lowProbe',z.And(clip(2)>=Q(3,2),clip(2)<=2),*off)
ask('highProbe',z.And(clip(8)>=Q(35,6),clip(8)<=8),*off)
ask('firstAbsent',x+4<0,3*x==4*d-8*y,d<=G,y>=Q(31,16))
ask('lowThreshold',clip(2)/6+e<Q(2,3),*off,e<=G)
ask('highThreshold',clip(8)/6+e>Q(2,3),*off,e>=-G)
case('midpointBlind',g==3,d==G,x==4+4*g/3+4*d/3,clip(2)==clip(8))
case('terminalClone',x==Q(9,4),y==3,x<y,t==1,t<Q(9,4))
case('traceClone',x==Q(1,5),y==Q(2,15),x+y==Q(1,3))
case('separateCouplings',k==2,g==0,k/2+g*1<Q(9,4))
# Recheck selected witness coordinates against exact tables.
def read(file):
    with open(file+'.csv') as f:return list(csv.DictReader(f))
def at(name,x):
    r=models[name].eval(x)
    return Fraction(r.numerator_as_long(),r.denominator_as_long())
assert at('mixedRival',x)==at('rankFour',x)==Fraction(4,25)
assert at('negativeBranch',t)==Fraction(5,4) and at('overlap',x)+at('overlap',y)==0
assert any(r['case']=='tie' and r['main_first']=='-1' for r in read('orders'))
assert at('separate',t)==at('separateCouplings',k)/2==1
assert at('upperThreshold',t)+at('upperThreshold',x)>Fraction(3,4)
assert any(r['case']=='odd' and r['high']=='1' and r['bits']=='10' and r['prediction']!=r['main_first'] for r in read('orders'))
assert len({r['trace16'] for r in read('exits') if r['gap']=='3' and r['dF_bit']=='1'})==1
assert at('terminalClone',y)==3 and at('traceClone',x)+at('traceClone',y)==Fraction(1,3)
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
