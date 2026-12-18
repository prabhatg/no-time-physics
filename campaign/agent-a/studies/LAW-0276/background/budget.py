from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
ctx.prec=180
o=A(3)/10
a=A('1e-9')
cap=o/3400/10*a**2
target=1-o*(1+A(1)/3400)
lim=6*(cap/(target-2*cap)).sqrt()
print('no late impulse. phi cap, mu max, sigma today/M min',*[x.str(10) for x in (cap,lim,(6*(target-2*cap)).sqrt()/lim)])
print('mu=1 phi floor',(target/38).str(10))
for mu in ('1e-12','1e-6','.2','1'):
    u=A(mu)
    lower=u*u*target/(36+2*u*u)
    print('mu, early phi / radiation lower',mu,(lower/(10*cap)).str(10))
f,w,d,t=Reals("f w d t")
def check(s,expected,*eq):
    q=Solver();q.add(*eq)
    ans=q.check();print(s,ans);assert ans==expected
base=[f>=0,d>=0,w>=0,t>=0,t==w+2*f,36*f>=d*w]
check("kinetic floor",unsat,*base,f*(36+2*d)<d*t)
check("balanced regular tiny",sat,*base,d*10**24==1,t*34000==23797,f*10**24<=9)
check("balanced mu>=1e-6",unsat,*base,d*10**12>=1,t*34000==23797,f*10**24<=9)
check("post-BBN kick evades",sat,f>=0,d==1,t*34000==23797,t==w+2*f,36*f>=d*w,w>0)
