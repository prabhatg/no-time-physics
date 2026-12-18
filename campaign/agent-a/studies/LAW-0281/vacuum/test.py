"""One-loop volume and curvature checks for free species."""
import z3 as z
from flint import arb as A,ctx
from fractions import Fraction as Q
ctx.prec=192
def show(*row):print(*(x.str(12) if isinstance(x,A) else x for x in row))
def check(label,goal,*expr):
    s=z.Solver()
    s.add(*expr)
    a=s.check()
    print(label,a)
    assert a==goal
# Reuse the printed axis balls from LAW-0280. Both tensors have norm² 2.
X=A('-0.21652149 +/- 6.62e-9')
Y=A('-0.24487321 +/- 6.53e-9')
CX=A('0.01163727 +/- 4.72e-9')
CY=A('0.01385542 +/- 7.99e-9')
K=(2*X+Y)/3
show('uniform mean, residuals, ratio', K,X-K,Y-K,Y/X)
show('fixed-axis TT slopes mean, difference',(3*CX+2*CY)/5,CY-CX)
assert X-K>0 and Y-K<0
x,y,c=z.Reals('x y c')
assert A('-.216522')<X<A('-.216521') and A('-.244874')<Y<A('-.244873')
check('common offset',z.unsat,x*10**6>-216522,y*10**6< -244873,x+c==0,y+c==0)
n,f=z.Ints('n f')
check('all fermions',z.unsat, n==0,f>=1,n-2*f==0)
check('minimal partner count',z.unsat, n>=0,f>=1,n-2*f==0,n<2)
check('minimal partner witness',z.sat, n==2,f==1,n-2*f==0)
check('two masses',z.unsat, x+y==0,x+2*y==0,z.Or(x!=0,y!=0))
check('finite weights',z.sat,x+y+c==0,x+2*y+4*c==0,c==1,x==2,y==-3)
check('paired minimal sign failure',z.unsat,0<=c,c*4<1,6-24*c<=0)
pi=A.pi()
def J(a,u):   # ∫_{1/u²}^∞ s^-2 exp(-a*s) ds, a=m², u=cutoff
    r=a/(u*u)
    return u*u*(-r).exp()+a*(-r).ei()
def V(a,u):
    return (u**4*(-a/(u*u)).exp()-a*J(a,u))/2
def convert(q):return A(q.numerator)/q.denominator
a=A(1)/16
for reg,scales in [('sharp',[A(1)]),('mixed',[A(1)/2,A(2)])]:
    for xi in [Q(0),Q(1,6),Q(1,4),Q(1,3)]:
        amp=(6-24*convert(xi))*sum(J(a,u) for u in scales)/(len(scales)*12*pi)
        show(reg,'xi',xi,'inverse G Dirac, Majorana',amp,amp/2)
        assert (xi<Q(1,4) and amp>0) or (xi==Q(1,4) and amp==0) or (xi>Q(1,4) and amp<0)
# Fixed reference mass unit μ. Increase u without rescaling the constituent masses.
b=[8,44,56,92]
f=[20,20,80,80]
assert [sum(i**p for i in b)-sum(j**p for j in f) for p in range(3)]==[0]*3
def Str(g):return sum(g(A(i)/1000) for i in b)-sum(g(A(i)/1000) for i in f)
finite=Str(lambda a:a*a*a.log())/(64*pi*pi)
show('unequal vacuum limit',finite)
assert abs(finite)>A('1e-10')
for u in [4,16,256,4096]:
    vac=-Str(lambda a:V(a,A(u)))/(32*pi*pi)
    show('cutoff, unequal vacuum',u,vac)
assert abs(vac-finite)<A('1e-14')
limit=A(2).log()/(6*pi)
show('three paired blocks curvature limit',limit,'G M²',1/limit)
prev=A(0)
for u in [4,16,256,4096]:
    g=sum(h*J(A(m2),A(u)) for h,m2 in zip([2,-3,1],[1,2,4]))/(12*pi)
    show('cutoff, 1/(GM²), deficit',u,g,limit-g)
    assert prev<g<limit
    prev=g
assert limit-prev<A('1e-8')
