"""Integer flux and exact real arithmetic. Every exclusion searches for a violation."""
import z3 as z
from collections import Counter
Q=z.Q
queries=[];ans=[];sat={}
def ask(name,goal,*premises,want='unsat'):
    t=z.Solver();t.set(timeout=15000)
    t.add(*premises,goal if want=='sat' else z.Not(goal))
    queries.append('; '+name+'\n'+t.sexpr()+'(check-sat)\n(reset)\n')
    r=str(t.check());ans.append(r)
    print(name,r,flush=True)
    assert r==want
    if r=='sat':
        m=t.model();sat[name]=m
        print(' '.join(sorted(str(i)+'='+str(m[i]) for i in m)))
def case(name,*constraints):ask(name,z.BoolVal(True),*constraints,want='sat')
w,d,s,h,n,x,y=z.Ints('w d s h n x y')
cap=[w>=-1,w<=1,d>=-1,d<=1,z.Or(s==1,s==-1)]
target=z.And(w==-s,d==-s)
ask('neutral',target,*cap,w+d+2*s==0)
ask('neutralMatter',target,*cap,w+d+2*s+x+y==0,x+y==0)
ask('sameSignCollision',z.BoolVal(False),*cap,w+d+4*s==0)
case('oppositeKeys',*cap,w==0,d==0,s==1,2*s-2*s+w+d==0)
case('spare',*cap,s==1,w==-1,d==0,h>=-1,h<=1,w+d+h+2*s==0)
case('lostBoundary',*cap,w+d+2*s==h,h==1,w==-1,s==1)
for N in range(2,10):
    if N<5:case('alias'+str(N),*cap,s==1,z.Not(target),w+d+2*s==N*n)
    else:ask('noAlias'+str(N),target,*cap,w+d+2*s==N*n)
for L in (1,2,8,32,128):
    E=z.IntVector('e',L)
    empty=[E[i]==E[i-1] for i in range(1,L)]
    ask('chain'+str(L),z.And(target,*[u==-2*s for u in E]),*cap,E[0]==w+d,-E[-1]==2*s,*empty)
for m in (1,2,3,4,8):
    E=z.IntVector('flow',m)
    ask('layer'+str(m),sum(t*t for t in E)>=(4 if m==1 else 2),sum(E)==2,*[z.And(t>=-2,t<=2) for t in E])
ask('integerCost',x*x>=x)
ask('linkHop',z.And(x-s==w-s,y+s==d+s),x==w,y==d)
ask('mirror',x==n-1-y,n==4*h,x==h,y==3*h-1)
ask('capacity',y>=1,x+y==2,x<=1)
case('stale',w==0,d==0,h==1,x==0,w+d+x==0)
a,b,c,e,f,g,j,k,m,p,r,t,u,v,l=z.Reals('a b c e f g j k m p r t u v l')
sq=lambda a:a*a
ask('energy',sq(a)<=9*sq(b),a>=0,a<=3*b)
ask('gap',a<=b,a>=0,b>=0,c>1,c*a<=b)
ask('increment',a==4*k,a-2*k==2*k)
ask('quadratic',k*sq(a+2)-2*k*sq(a+1)+k*sq(a)==2*k)
def law(t):return k*sq(t)*(e+(1-e)*sq(4-sq(t))/9)
ask('unit',law(1)==k)
ask('double',law(2)==4*k*e)
ask('positive',law(t)>0,t!=0,k>0,e>0,e<=1)
case('rival',k==Q(1,4),law(1)==k,law(2)==Q(1,4),e>=0,e<=1)
ask('bareScreen',z.And(4*a<=a+2*m,4*a<=4*m),3*a<=2*m,m>=0)
ask('singleScreen',z.And(a+2*m<=4*a,a+2*m<=4*m),3*a>=2*m,a<=2*m)
ask('doubleScreen',z.And(4*m<=4*a,4*m<=a+2*m),a>=2*m,m>=0)
ask('zeroPhase',sq(a+b)==0,a==-b)
ask('route',sq(a+b)+sq(a-b)==2*(sq(a)+sq(b)))
ask('blindBias',p*f+p*g==p*(f+g))
ask('beatsCopy',f>p*(f+g),f*(1-p)>p*g)
ask('signOdds',a*(p*f+(1-p)*g)==p*f,a==p*f/(p*f+(1-p)*g),p*f+(1-p)*g>0)
ask('halfRate',17*a+8==Q(25,2),34*a==9)
case('tagAttack',17*a+8*b==Q(25,2),b==1,a>=0,a<=1)
cal=[4*v*v==2*v+1,v>0,2*p==1+9*v/25]
ask('ideal',z.And(645623<1000000*p,1000000*p<645624),*cal)
ask('attackLoss',u<Q(39,100),*cal,u==(1-7*v/25)/2)
ask('ledger',l+(1-l)*(1-f)+(1-l)*f*(g+(1-g)*(p*(1-r)+(1-p)*(1-r)+p*r+(1-p)*r))==1)
ask('exactH',48*a<Q(837,10**11),a>=0,10**26*a<17416905407085017)
ask('scale',sq(a-b)==sq(a)+sq(b)-2*a*b)
# Reconstruct counterexamples in the corresponding physical sectors.
def num(key,u):
    v=sat[key][u]
    return v.as_long() if z.is_int_value(v) else float(v.as_fraction())
for N in (2,3,4):
    key='alias'+str(N)
    W,D=num(key,w),num(key,d)
    assert (W+D+2)%N==0 and (W,D)!=(-1,-1)
assert num('spare',h)==-1 and num('lostBoundary',d)==0
assert num('oppositeKeys',s)==1 and num('stale',x)==0
import csv
with open('selector.csv') as fp:sel=list(csv.DictReader(fp))
assert abs(float(sel[2]['validFactor'])-(17*num('tagAttack',a)+8)/25)<1e-9
with open('spectra.csv') as fp:rows=list(csv.DictReader(fp))
assert any(float(i['k'])==num('rival',e)/4 and i['L']=='8' and float(i['rawF'])>.28 for i in rows)
print(Counter(ans))
open('queries.smt2','w').writelines(queries)
open('expected.log','w').writelines(r+'\n' for r in ans)
