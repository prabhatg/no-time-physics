from flint import arb as R,ctx
from z3 import *
ctx.prec=128
d=R('.020')
c=8/R('.938272')**2
L=R('.122')*R('2.0071e-15')
t=2*R.pi()*R('2.1e-9').sqrt()
g0=R('.001130')
q=2*d*(d/(6*c)).sqrt()/3
s=(3*d*c).sqrt()
margin=(g0-q)*3*(g0*t/R('1.06'))**2/L
print('c q s cap_margin',*[v.str(12) for v in (c,q,s,margin)])
assert margin>1
H0=R('1555848.307')**2/(R(3).sqrt()*R('2.435e18'))
target=R('32.9404')+(g0*t/(R('.94')*H0)).log()/2+R('.1')
print('target ceiling',target.str(12))
assert target<R('32.80')
B=R('.45')
def g(x):return g0+x*(d+x*(s+x*c))
gp=d+B*(2*s+3*B*c)
r=2/(1+(1+4*gp/3).sqrt())
n=8192
I=sum(1/g(B*i/n) for i in range(1,n+1))*B/n
for m in [1,2]:
    add=(r-m+r*(g(B)/g0).log())/3
    print('init g0 mult, min ratio, right sum, lag, floor',m,*[v.str(12) for v in (r,I,add,I+add)])
    assert I+add>R('33.00')
# Algebraic checks, arbitrary positive reals
x,y,k,z,u=Reals('x y k z u')
def check(name,*args):
    solver=SolverFor('QF_NRA')
    solver.add(*args)
    solver.set(timeout=10000)
    ans=solver.check()
    print(name,ans)
    assert ans==unsat
check('maximum',x>=0,y>0,k>0,6*k*y*y*x-2*k*x**3>4*k*y**3)
check('lag_barrier',x>0,y>0,x<=1,k>0,z<=k,3*(1-x)==k*x*x,3*y*(1-x)-z*y*x*x<0)
check('comparison',u>=0,x>=0,y>=x,3*(x-u)>3*(y-u))
check('translated_cubic',y>=0,k>0,3*k*x*x<=y,x>=0,9*k*k*x*x>3*k*y)
