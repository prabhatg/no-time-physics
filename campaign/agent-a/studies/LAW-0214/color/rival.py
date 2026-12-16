import sympy as s
import z3 as z
from itertools import product
d,k,w,t,a=s.symbols('d k w t a', positive=True)
b=t+2*k/d
l=d*w**2/(t*b)
m=(1-d)*w**2/(1-l)
weights=[(1-l)/2,(1-l)/2,l*t/(b+t),l*b/(b+t)]
offsets=[a,-a,-b,t]
for i,goal in enumerate((1,0,w**2,-2*k*w**2)):
    moment=sum(p*x**i for p,x in zip(weights,offsets))
    assert s.cancel((moment-goal).subs(a**2,m))==0
    print('centered moment',i,goal)
assert s.cancel((1-l)*m/w**2-(1-d))==0
print('mirror weight',1-d)
def check(name,*args):
    S=z.Solver()
    S.add(*args)
    r=S.check()
    print(name,r)
    assert r==z.unsat
x,y,m=z.Reals('x y m')
check('variance in band',x>0,x<1,y>0,y<x,m*(1-y)==1-x,z.Or(m<=0,m>=1))
for v in (z.Q(1,2),z.Q(9999999,10**7)):
    j,n=z.Ints('j n')
    check('constant resonance '+str(v),j>=-1,j<=1,n>=-1,n<=1,2*(j+n)*v-2*n==v)
# Count promotions by rearrangement, unchanged state counts. Unpacked Dirac and scalars.
p,q,h=z.Ints('p q h')
check('complete groups',p>=0,3*p<=18,q>=0,3*q<=51,p+q>23)
def report(name,limits):
    for h in [0,1]:
        vals=[4*sum(row[:2])+sum(row[2:])+12*h-42 for row in product(*(range(n//3+1) for n in limits))]
        print(name,h,'total',len(vals),'negative',sum(t<0 for t in vals),'zero',vals.count(0),'range 6b',min(vals),max(vals))
report('independent spin repacking',[18,52,36,102,2])
