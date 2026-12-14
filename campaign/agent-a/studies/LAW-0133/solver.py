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
def ok(i):return z.And(i>=0,i<8)
def edge(i,D,l,P):return z.And(ok(i),4<=D,D<=6,P==z.If(D+i>=8,1,0),l==i+D-8*P)
h1=edge(i,D,l,P);h2=edge(l,L,f,T);h3=edge(f,U,o,X);h4=edge(o,A,B,Y)
ask('capacity',ok(l),h1)
ask('inverse',(l-D)%8==i,h1)
ask('recovery', (P==1)==(l<D),h1)
ask('no-double-low',P+T>=1,h1,h2)
ask('no-four-high',P+T+X+Y<=3,h1,h2,h3,h4)
ask('energy-stock',3*i+3*(7-i)==3*l+3*(7-l),h1)
ask('donor',z.If(P==0,z.And(l-i>=4,l-i<=7-i),z.And(i-l>=2,i-l<=i)),h1)
ask('minimal-margin',192*z.Abs(l-i)-(129+48*P)>=207,h1)
ask('paid-empty',25*N+6*K>1856,K>=0,N>=75)
ask('paid-cut',(25*N+6*K<=1856)==(K<=42),N==64)
ask('count-band',z.And(K>=32,K<=48),ok(i),ok(l),l==i+D-8*K,D>=256,D<=384)
ask('phase',K==40,ok(i),ok(l),l==i+320-8*K)
ask('free-flight',t>0,t*p==64+x*i,p>0,x>=0,ok(i))
ask('failed-start',p!=0,t*p==64+x*i,x>=0,ok(i))
ask('conditional-swap',l>=4,h1,P==0)
for s0 in range(8):
    ask('past-digit-'+str(s0), P==z.If(s0<D,1,0),h1,l==s0)
    ask('swap-flag-'+str(s0),(l>=4)!=(7-l>=4),h1,l==s0)
for offset,width in [(0,1),(1,2),(3,1)]:
    hyp=(4*x>=offset,4*x<offset+width,0<=y,y<1,u*width==4*x-offset,4*v==offset+width*y)
    ask('baker-square-'+str(offset),z.And(0<=u,u<1,0<=v,v<1),*hyp)
    ask('baker-decode-'+str(offset),z.And(4*v>=offset,4*v<offset+width),*hyp)
    ask('baker-inverse-'+str(offset),z.And(a==x,b==y),4*a==offset+width*u,width*b==4*v-offset,*hyp)
for H in [0,1]:
    sub=str(H)
    F=Q(3*(1+H),4);G=Q(9,8);bypass=Q(9,64)
    ask('delay-'+sub,(y>x)==z.BoolVal(bool(H)),x==32+Q(1,4)+2*G+e,y==32+2*F,e>=-Q(1,4),e<=Q(1,4))
    ask('stress-'+sub,8*x==27*(1+H),x==4*F*G)
    ask('cost-'+sub,64*x==25+6*H,x==(F+G)/8+bypass+Q(1,64))
    ask('closed-paid-'+sub, w+u==3*z.Abs(l-i),h1,P==H,u==F+G+bypass,w==3*z.Abs(l-i)-u)
    for M in [2,4]:
        Z=Q(H,16*M*M)
        ask('longitudinal-'+sub+'-'+str(M),4*x-2*x==Q(H,8*M*M),x==Z)
        ask('mask-'+sub+'-'+str(M),4*x*y-2*u==(0 if M==2 else -Q(3*H,204800)),
            x==Z,y==(1-64*x)*(1-192*x)/100,u==x*(1-64*x)**2/100)
ask('conjugate-transfer',g+2*m*h+2*u==0,g==4*x*y-2*u,m*h==-2*x*y)
ask('boundary',z.And(i*(8-i)>=0,i*(8-i)<=16),ok(i))
ask('cycle-gap',z.Abs(8*K-5*N)>=1,N%8!=0)
ask('edge-square',(x+y+u+v)**2<=4*(x*x+y*y+u*u+v*v))
ask('variance-mini',x*x+y*y>=Q(1,128),x+y==Q(1,8))
ask('probabilities',z.And(y==Q(3,8),v==Q(1,4)),x==0,y==u,x+y==Q(3,8),u+v==Q(5,8))
ask('parity',(l-i)%2==0,h1,D!=5)
# SAT attacks. Re-evaluate the witness values using host integer arithmetic.
case('swap',h1,P==0,edge(7-l,L,f,T),T==0)
case('miss',h1,h2,h3,P==0,X==0)
case('smaller',ok(i),D==3,P==0,i+D<8,l==i+D,h2,T==0)
case('short-work',K==43,N==64,25*N+6*K>1856,8*K==D,D>=256,D<=384)
case('same-stock-ambiguity',h1,edge(i,L,f,T),P!=T)
case('three-high',h1,h2,h3,P+T+X==3)
case('hidden-feed',h1,P==0,edge(l-1,L,f,T),T==0)
case('energy-scale',h1,P==1,6*z.Abs(i-l)<129+48*P)
for name,M in models.items():
    get=lambda expr:M.eval(expr).as_long()
    if name=='short-work':
        assert get(D)==344 and get(K)==43
        assert (24*6+40*5)//8==43 and 25*64+6*get(K)>1856
        continue
    r0=get(i)
    def apply(r0,d,s,h):
        a,b,c=map(get,[d,s,h])
        assert (4<=a<=6 or name=='smaller') and r0+a==8*c+b and 0<=b<8
        return b,c
    r1,j1=apply(r0,D,l,P)
    if name=='energy-scale':
        assert 6*abs(r1-r0)<129+48*j1
        continue
    rr={'swap':7-r1,'hidden-feed':r1-1,'same-stock-ambiguity':r0}.get(name,r1)
    r2,j2=apply(rr,L,f,T)
    if name in ['miss','three-high']:
        r3,j3=apply(r2,U,o,X)
        assert (j1==j3==0 if name=='miss' else j1+j2+j3==3)
    elif name=='same-stock-ambiguity':assert j1!=j2
    else:assert j1==j2==0
print("replayed",len(models),"witnesses")
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
