from fractions import Fraction as F
from sympy import symbols, integrate
from flint import arb
from z3 import Reals, SolverFor, unsat, Or
import csv
r,t=symbols('r t')
def moment(k):
    v=((2-t)**2-r*r)**2/16
    return sum(integrate(6*r*r*v**k,(r,0,end),(t,a,b)) for end,a,b in [(t,0,1),(2-t,1,2)])
assert moment(0)==1
p2,p3=F(moment(1)),F(moment(1)*moment(2))
print('ordered chain probabilities conditional on interval membership',p2,p3)
x,y,h=Reals('x y h')
for d in (2,4):
    # Positive integer possibilities over-approximated by a union of intervals.
    w=SolverFor('QF_NRA')
    q=10**d*x**d*h
    w.add(h>=F(4,5),h<=F(5,4),x>=1,y>=1,Or(x==1,x>=2),Or(y==1,y>=2),
          Or(x<=2,y==1),q>=9**d*2**(d//2)*y**d,q<=11**d*2**(d//2)*y**d)
    assert w.check()==unsat
    print('small height exclusion',d,unsat)
p=F(12,25)**4
u=2*((1-F(49,50)**2)/4)**2
def bound(a,b,c):
    assert F(4,5)<=F(b,a)<=F(5,4)
    T=min(1,a*(a-1)*(a-2)*p**3*p3)*min(1,b*(b-1)*(p/4)**2*p2)
    return T, T*(1-(1-u)**c)
def upper(y):
    return -int((-y*10**12)//1)
print('d=4 ticks 1e-12 rounded up, chain and joint')
for h in (16,32,64,128):print(h,*map(upper,bound(h,h,2*h)))
for mode in ['fixed','poisson']:
    pairs=[bound(*map(int,(q['hS'],q['hM'],q['hE']))) for q in csv.DictReader(open('panel.csv')) if q['d']=='4' and q['mode']==mode and q['r']!='0']
    print(mode,'conditional total over 128, upper ticks',*[upper(sum(v)) for v in zip(*pairs)])
