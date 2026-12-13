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

i,l,f,o,N,K,P,T,D,L,U,X,Y,A,B=z.Ints('i l f o N K P T D L U X Y A B')
def ok(x):return z.And(x>=0,x<=15)
def edge(i,l):return z.And(ok(i),ok(l),z.Or(l==i+5,l==i-3))
def phase(i):return z.If(i==3,-1,(5*i)%8)
bo=[ok(i),ok(l),l==i+5*N-8*K]
ask('ledger',159+6*i==129+48*X+6*l,l==i+5-8*X)
ask('next64',z.And(K>=39,K<=41),*bo,N==64)
ask('allMultiples',z.And(K>=5*L-1,K<=5*L+1),*bo,N==8*L)
ask('tag',K==5*L+i/8-l/8,*bo,N==8*L)
ask('conditionalMinimax',z.And(2*K>=79+2*(i/8)-1,2*K<=79+2*(i/8)+1),*bo,N==64)
ask('midpoint',e>=1,x-39<=e,41-x<=e)
ask('halfStock',e>=Q(1,2),x-39<=e,40-x<=e)
ask('learn',P==(K+4)/8,ok(i),ok(l),l==i+64*P-8*K)
ask('twoPrefixes',P==T,ok(i),ok(l),ok(f),ok(o),l==i+24*P-8*K,o==f+24*T-8*K)
ask('forcedLow',X==0,ok(i),ok(l),i<=2,l==i+5-8*X,z.Or(X==1,X==0))
ask('forcedHigh',X==1,ok(i),ok(l),i>=11,l==i+5-8*X,z.Or(X==1,X==0))
case('twoFeeds16',P==4,T==5,K==9,i==8,l==0,f==0,o==8,l==i+16*P-8*K,o==f+16*T-8*K)
case('lowCount',*bo,N==64,K==39,i==3)
case('highCount',*bo,N==64,K==41,i==11)
case('switchSupply',ok(i),ok(l),l==i+64*4-8*K,K==32,i==0)
ask('phaseStep',(5*l)%8==(5*i+1)%8,edge(i,l))
ask('period',(N%8==0)==((5*N)%8==0))
ask('noSwitch',z.And(i/8==l/8,f/8==o/8),edge(i,l),edge(f,o),i%8==f%8,i!=f,l!=o)
ask('onlyPred',i==6,edge(i,3))
ask('seven',i==11,ok(i),phase(i)==7)
ask('cannotLeave',i/8==l/8,edge(i,l),phase(i)==7)
ask('sharpGap',D<=N+phase(l)-phase(i),ok(i),ok(l),N>=8,N%8==0,D>=1,D<=N+1,
    (5*i+D)%8==(5*l)%8,z.Implies(l==3,z.And(D==1,i==6)),z.Implies(D==N+1,phase(i)!=7))
ask('telescoped',L<=N*K+8,L<=N*K+phase(l)-phase(i))
# Finite graph. Deleting the nonzero cycle hypotheses is tested separately.
rows=list(csv.DictReader(open('certificate.csv')))
edges=[(int(r['s']),int(r['t']),int(r['dual_drop'])) for r in rows]
Vlist=[(s,t,(s+5-t)//8) for s,t,_ in edges]
V=z.IntVector('potential',16)
diffs=[V[t]-V[s]==5-8*h for s,t,h in Vlist]
ask('potentialUnique',z.And(*[V[i]==V[0]+i for i in range(16)]),*diffs)
ask('capacity14',z.BoolVal(False),*diffs,*[z.And(v>=0,v<=14) for v in V])
case('capacity15',*diffs,*[z.And(v>=0,v<=15) for v in V])
for s,t,h in edges:
    ask('dual_%02d_%02d'%(s,t),(2*i-15)**2-85<=D,i==s,D==h)
R=z.IntVector('representative',8)
# Lower variance via an exact binary choice of residue representatives
ask('varMin',8*sum(v*v for v in R)-sum(R)*sum(R)>=336,*[z.Or(v==j,v==j+8) for j,v in enumerate(R)])
ask('stationary',x==Q(5,8),u==u+5-8*x)
ask('meanOnly',u==u+5-8*x,x==Q(5,8))
ask('workShift',u==x+5-8*g,u==(1-g)*(x+5)+g*(x-3))
ask('phaseInvisible',a*a+b*b==1,a==Q(3,5),b==Q(-4,5))
ask('signChange',(a+b)**2==Q(49,25),a==Q(3,5),b==Q(4,5))
ask('survival',z.And(3*x+5*y>0,5*y<3*x),x==1,y==Q(1,2))
case('weakBalance',x==Q(5,8),u==u+5-8*x,u==0,K==64)
case('fixDouble',x==Q(81,64),y==Q(513,64),3*x+5*y==Q(351,8))
case('visibleFlip',x==Q(5,11),x<Q(1,2))
ask('phasePair',x==Q(351,64),8*x==Q(351,8))
ask('stressRange',z.And(2781<=27*(64+K),27*(64+K)<=2835),*bo,N==64)
ask('lagBoundary',z.And(-2<=i+l-f-o,i+l-f-o<=2),*[z.Or(u==1,u==0) for u in [i,l,f,o]])
ask('bulkResponse',4*x*(1-64*x)*(1-192*x)-2*x*(1-64*x)**2==0,x==Q(1,64))
ask('bulkOther',4*x*(1-64*x)*(1-192*x)-2*x*(1-64*x)**2==Q(-3,2048),x==Q(1,256))
ask('negativeSlope',w<Q(1,2),w>0,9*w*w==2)
# Independent checks of all SAT cases.
assert all(models['capacity15'][v].as_long()==j for j,v in enumerate(V))
for label,ks,ss in [('lowCount',39,3),('highCount',41,11)]:
    assert any(int(r['future_count'])==ks and int(r['stock'])==ss for r in csv.DictReader(open('histories.csv')))
assert {models['twoFeeds16'][P].as_long(),models['twoFeeds16'][T].as_long()}=={4,5}
assert models['switchSupply'][K].as_long()==32
assert Fraction(81*3+513*5,64*8)==Fraction(351,64)
assert models['weakBalance'][K].as_long()==64
assert Fraction(5,11)<Fraction(1,2)
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
