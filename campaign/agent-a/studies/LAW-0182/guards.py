from z3 import *
import sys
from fractions import Fraction as F
from pathlib import Path
counts={'sat':0,'unsat':0}
def check(name,A,target=None):
    s=Solver()
    s.add(*A)
    r=s.check()
    assert r!=unknown and (target is None or r==target)
    counts[str(r)]+=1
    print(name,r)
    if r==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in A)
        return m
a,b,c,d,e,f,r,s,t,w,x,y=Reals('a b c d e f r s t w x y')
check('pin complete difference',[a>=0,b>=0,c>=0,d>=0,a<=b,c<=d,a==c,If(a<=b,a,b)!=If(c<=d,c,d)],unsat)
check('odd mixed response',[x==-x,x!=0],unsat)
check('independent velocities',[a>0,b>0,c>0,d>0,a*d!=b*c],sat)
check('rotation lock',[a==b,c==d,a*d!=b*c],unsat)
check('negative one link Grassmann',[a>1,2*a*b== -1,b>=0],unsat)
check('odd winding',[a<0,a*a*a>=0],unsat)
check('closed square Grassmann',[a<0,a*a*a*a>0],sat)
check('grounded W2 unscreened',[x>0,(2+x)*y==1,x*y>=x/2],unsat)
check('W3 unequal dressings allowed',[a>0,b>0,a!=b],sat)
check('reflected one band odd',[a==-a,b!=0,a*b!=0],unsat)
check('mass tie',[a>0,b>0,8*a*b==1,100000*a<1,b<10000],unsat)
check('local rival',[a>0,b>0,c==0,a+c*b==a,a+b!=a],sat)
check('continuous mismatch',[a>0,b>0,c>0,d>0,100*a*d>125*b*c,100*a*d<103*b*c],unsat)
check('stiffness excludes quadratic in box',[x>=4.30,x<=4.46,x>10],unsat)
# All records below are rounded six-place summaries of target jackknifes.
data=Path('phase.log').read_text().split('record ')[1].splitlines()
mu=[F(a) for a in data[0].split()]
sd=[F(a) for a in data[1].split()[1:]]
def rational(q):return Q(q.numerator,q.denominator)
def test(name,k,t0,grid,minpart):
    # fixed grid is a restriction. Use exact rational expressions.
    q=list(map(F,grid))
    W=[Real('w'+str(i)) for i in range(len(q))]
    tests=[z>=0 for z in W]+[W[-1]>=rational(F(minpart))*Sum(W)]
    for j in range(t0,7):
        i=k+j-t0
        h=sum(z*rational((v**j+v**(12-j))/(v**t0+v**(12-t0))) for z,v in zip(W,q))
        rad=3*sd[i]+F(2,1000000)
        tests+=[h>=rational(mu[i]-rad),h<=rational(mu[i]+rad)]
    m=check(name+' '+str(q[-1])+' minPart '+minpart,tests)
    if m:
        ans=[m.eval(z).as_fraction() for z in W]
        print('first observed weights',*(str(v)+'=%.10f'%p for p,v in zip(ans,q) if p>0))
for name,k,t0,mid,tail in [('gA',0,0,400,740),('gD',7,0,275,740),('c0',14,1,461,600),('cA',20,1,334,600),('cD',26,1,270,600)]:
    grid=sorted(set([F(v,1000) for v in range(10,mid-10,40)]+[F(v,1000) for v in range(mid-10,mid+11)]))
    test(name,k,t0,grid,'0')
    for p in ['.001','.1']:test(name,k,t0,grid+[F(tail,1000)],p)
check('leading log invariant',[a>0,b>0,x>0,s>=0,x*t==s,r==s*x,(b+r)-(a+t)*x*x!=b-a*x*x],unsat)
check('finite strength exact lock',[a>0,b>0,x>0,s>=0,x*t==s,r==s*x,b!=a*x*x,b+r==(a+t)*x*x],unsat)
check('near equality requires weak strength',[x==Q(4,5),a>0,a<9,b>11,s>=0,x*t==s,r==s*x,a+t<100,b+r<=(a+t)*x*x*Q(10201,10000)],unsat)
check('positive response bound',[x>0,x<=1,(1-x*x)<(1-x)*(1-x)],unsat)
print(counts)
