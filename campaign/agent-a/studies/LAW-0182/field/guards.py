"""Analytic guards for the fixed electric winding transfer."""
import z3 as z
from math import exp,asinh
print('Z3',z.get_version_string())
def guard(name,*claims):
    s=z.SolverFor('QF_NRA')
    s.add(*claims)
    result=s.check()
    print(name,result)
    assert result==z.unsat
x,y,b,k,r,c,t=z.Reals('x y b k r c t')
guard('magnetic sine bound',b>0,k>0,k*(1+b*x)<=1,x>=0,x<=2,y==2*x-x*x,b*k*k*y>2*(1-k))
guard('negative Poisson multiplier',0<r,r<1,x>=0,x<=2,1-2*r*(1-x)+r*r<=0)
guard('multiplier normalization fails',0<r,r<1,b*(1-r)**2==2*r,
    (1+b*x)*(1-r)**2!=1-2*r*(1-x)+r*r)
guard('lag tail recurrence fails',0<r,r<1,c*(1-r*r)==1+r*r,
    (t+c)*(1-r)+r-r*((t+1+c)*(1-r)+r)!=(t+c)*(1-r)**2)
print('Uniform F, one-link negative tail of bare K convolution')
for m in [.10652,.1]:
    r=exp(-8*asinh(m/2))
    c=(1-r)/(1+r)
    C=(1+r*r)/(1-r*r)
    for F in [0,2,5,10,20]:
        t=F+1
        prob=c*c*r**t*((t+C)/(1-r)+r/(1-r)**2)
        print(m,F,'%.8g'%prob)
