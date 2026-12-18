from flint import arb as R,ctx
from z3 import *
from itertools import product
ctx.prec=120
def pr(*a):print(*(v.str(11) if isinstance(v,R) else v for v in a))
def ck(label,*items,goal=unsat):
    s=Solver()
    s.add(*items)
    r=s.check()
    print(label,r)
    assert r==goal
m=R(1)/4
b=1+m
c2=b.log()*(2/(m*(2+m))+1/b)
pr('m',m,'E0',b.log(),'c_m^2',c2,'c_m',c2.sqrt())
for j in range(4):
    pr('corner',j,'E',(b+2*j).log())
half=((b+3+(1+3)/(b+3))/2).acosh()
pr('odd half-pi E',half,'strobe pi gap at least',R.pi()-(b+6).log())
assert half>b.log() and R.pi()>(b+6).log()
for m in [R(1)/100,R(1)/1000,R(1)/10**8]:
    pr('m',m,'c_m',((1+m).log()*(2/(m*(2+m))+1/(1+m))).sqrt())
x,y,z,t=Reals('x y z t')
ck('light',x>=0,y>=0,z>=0,t>=0,x+y+z+t==0,Or(x>0,y>0,z>0,t>0))
ck('pi transfer',x<0,y>=1,z>=0,y*x*x-(1+y*y+z)*x+y==0)
ck('zero inverse elasticity',x>0,y>0,z==-8*x*y,z>=0)
ck('signed counterterm',x==1,y==1,z==-8*x*y+t,z==0,goal=sat)
A,X,Y=Reals('A X Y')
bounds=[2349988<10**8*A,10**8*A<2349991,1163726<10**8*X,10**8*X<1163729,
        1385540<10**8*Y,10**8*Y<1385543]
ck('axis slopes',*bounds,Or(A<=0,X<=0,Y<=0,Y*1000<=1190*X))
ck('axis equality speed',x>0,y>0,z>0,x==y,x*z==y*t,z!=t)
ck('offset kills massless pole',x<0,y>0,z==0,x-y*z==0)
# Passive for one copy, activation of Agent B's sample.
for n in range(1,21):
    states=[(j+2*k,5**(n-j-k)*3**j*2**k,(n-j-k,j,k)) for j in range(n+1) for k in range(n-j+1)]
    bad=[(a,b) for a,b in product(states,repeat=2) if a[0]<b[0] and a[1]<b[1]]
    if bad:
        a,b=bad[0]
        print('first activation',n,'low, high (E, numerator, occupations)',a,b,
            'work numerator',(a[1]-b[1])*(b[0]-a[0]),'denominator',10**n)
        break
assert bad and n>1
ck('activated copies',x==a[0],y==b[0],z==a[1],t==b[1],(z-t)*(y-x)<0,goal=sat)
# Quantitative alternative after the obstruction, preserving all first vertices.
r=R('0.965747868152')
pr('finite-site response to a unit quadratic vertex',-2*r)
