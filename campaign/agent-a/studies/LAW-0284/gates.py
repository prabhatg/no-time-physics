from fractions import Fraction as F
from flint import arb as A,ctx
from z3 import *
from math import prod
ctx.prec=180
def show(*args):print(*(v.str(13) if isinstance(v,A) else v for v in args))
def num(t):return A(t.numerator)/int(t.denominator)
def check(name,*expr,want=unsat):
    s=Solver();s.add(*expr)
    assert s.check()==want
    print(name,want)
a,b,d,h=Ints('a b d h')
check('negative mixed channel',a>0,b<0,a+b>0,d==0,h==d*d-(a+b)**2,h>=0)
check('odd current with neutral',a==1,b==1,(a+b)%2==0,want=sat)
check('one species odd current',a%2==1,a%2==0)
# A torus with integer deck elements. Crossing parities of a lifted triangle add.
check('flat signs',a+b+d==0,(a%2+b%2+d%2)%2!=0)
check('growth from zero',a==0,b>1,a*b!=0)
# A star in coordinates of an active frame. Nonzero weights cannot balance.
p=Reals('p0 p1 p2 p3')
check('orthogonal star',*[x==0 for x in p],Or(*[x!=0 for x in p]))
# A balanced rival when an opposite spoke per axis is added.
check('paired spokes',a>0,b==a,a-b==0,want=sat)
check('equal refresh, unequal duration',a==3,b==10,d==6,h==5,a*b==d*h,h!=b,want=sat)
check('odd integer subdivision impossible',a==4,b==3,d==8,h*2==b,a*b==d*h # h integer, odd total step
)
check('held time, hidden refinement rational',a==4,b==3,d==8,2*a*b==d*b,a!=d,want=sat)
print('N normalized spin ratio, cost, relative leading coefficient / 8')
for N in (4,8,16,32,64,128):
    ratio=A(1)
    show(N,ratio,-ratio.log(),(A(4)/5)**N)
show('relative coefficient length',1/(A(5)/4).log(),'strip',1/(A(76)/55).log())
for n,G in [(4,68319313920),(8,4126865529514466304)]:
    u=F(G,75**n)
    T=258048**(4*n)
    q=0
    while 2**(4*q)*u<=16*256**4*T:q+=1
    # All scaled corrections at t>=2^q and |k|<=2^-q.
    frac=2*T*F(1,2**(4*q))/u
    assert frac*8*256**4<1
    show('old',n,'q',q,'scaled Z lower',num(u*(1-frac)),'upper',num(u*(1+frac)))
for n,p in [(4,F(1,3)),(8,F(220614071145824,447793568740719)*F(3,4))]:
    for w in [p,p**4]:
        se=(num(w*(1-w))/10000).sqrt()
        show('old, event probability and SE',n,num(w),se)
check('two-source power',a>=0,b>=0,d>=0,h>=0,d%2==0,Implies(d==0,h==0),
      3*a+4+2*b+2*d+h==8,Or(a>0,h>0,And(d!=0,d!=2)))
check('same-class repeated',a>=4,b==2*a-2,b+4<=2*a)
check('two different K squares',a>=1,b>=0,d>=0,b!=d,a+b*h==0,a+d*h==0)
check('one zero possible algebraically',a==1,b==1,h==-1,a+b*h==0,want=sat)
