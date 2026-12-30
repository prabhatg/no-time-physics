"""Independent two-slot boundary audit. Run alongside Xu2b.csv."""
import csv,math as m
from fractions import Fraction as F
from statistics import NormalDist
from itertools import product
for r in (F(1,5),F(1,2),F(2,3)):
    g=2/(1+r)
    mu=var=0
    for a,b in product((0,1),repeat=2):
        p=(1-r)**(a+b)*r**(2-a-b)
        y=g*(a+(1-a)*b)
        mu+=p*y
        var+=p*(y-2*(1-r))**2
    assert mu==2*(1-r) and var==g*g*r*r*(1-r*r)
    assert var/(2*r*(1-r))==2*r/(1+r)
c=299792458; dt=5.391247e-44
r=-m.expm1(-9.8*6.37e6/c**2)
step=2.207e-25*c**2*dt*m.tau/6.62607015e-34
def rate(width):
    prob=r**width
    g=width*(1-r)/(1-prob)
    return -m.log1p(-4*prob*(1-prob)*m.sin(step*g/2)**2)/(width*dt)
D,B=map(rate,(1,2))
print('iid %.10g pair %.10g ratio %.10g common gain response %.10g'%(D,B,B/D,2*r/(1+r)))
print('pair visibility deficit 20.0207s %.10g; 1/e years %.10g'%(-m.expm1(-B*20.0207),1/(B*31557600)))
print('conditional erase W at 300K %.8g'%(1.380649e-23*300*(-r*m.log(r)-(1-r)*m.log1p(-r))/(2*dt)))
z=NormalDist().inv_cdf(1-.0125/6)
rows=[list(map(float,x)) for x in list(csv.reader(open('Xu2b.csv')))[1:] if float(x[1])==1050.7]
assert len(rows)==6
for d in (D,B):
    for k in [0,2]:
        v=[(a-m.exp(-d*(t+k*x)*.001))/s for x,t,a,s in rows]
        print('rate %.8g extra %d max z %.8g rejects %d'%(d,k,max(v),sum(a>z for a in v)))
