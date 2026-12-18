from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
import sympy as s
from flint import arb,ctx
import z3
ctx.prec=164
def test(name,*constraints,goal=z3.unsat):
    sol=z3.Solver()
    sol.add(*constraints)
    t=sol.check()
    assert t==goal
    print(name,t)
# Six edge determinant. Scalar matching polynomial M, two SU2 eigenchannels.
x=s.symbols('x:6')
edges=[(0,1),(1,2),(2,3),(3,0),(1,4),(3,5)]
M=0
for mask in product((0,1),repeat=6):
    verts=[j for e,b in zip(edges,mask) if b for j in e]
    if len(verts)==len(set(verts)):M+=s.prod(t for t,b in zip(x,mask) if b)
# Real part u of quaternion, 1/4 u² average and u average zero.
u,r,c,d=s.symbols('u r c d')
# r is product of four sqrt(x), cos(phi)=c, sin(phi)=d
g=(M-2*r*c*u)**2-4*r**2*d**2*(1-u**2)
def value(phi):
    poly=g.subs({c:s.cos(phi),d:s.sin(phi)})
    avg=s.expand(sum(poly.subs(u,v) for v in [1,-1]+[0]*6)/8)
    assert avg.coeff(r)==0
    one=avg.subs(r**2,s.prod(x[:4]))
    # square-free coefficients via disjoint partitions in two chiralities
    coeff={a:b for a,b in s.Poly(one,*x).terms() if max(a)<=1}
    return sum(b*coeff.get(tuple(1-t for t in a),0) for a,b in coeff.items())
base=value(0)
for angle in (0,s.pi/4,s.pi/2,s.pi):
    ans=value(angle)
    assert ans-base==16*(s.cos(2*angle)-1)
    print('flux',angle,ans,9*(ans-base)*s.Rational(4,75)**3)
stiff=4*144*F(4,75)**3
print('flux second derivative',stiff,float(stiff))
A,B,C,D,alpha,beta,gamma,delta=z3.Reals('A B C D alpha beta gamma delta')
test('plaquette coboundary', (A+alpha-beta)+(B+beta-gamma)-(C+delta-gamma)-(D+alpha-delta)!=A+B-C-D)
test('tree removal',alpha==0,beta==A,gamma==A+B,delta==A+B-C,z3.Or(A+alpha-beta!=0,B+beta-gamma!=0,C+delta-gamma!=0))
test('single link sign',2*A+1==2*B,z3.IsInt(A),z3.IsInt(B))
test('double link survives',A==1,B==1,2*A==2*B,goal=z3.sat)
test('rank 2 helicity',A<=2,A>=-2,A==4)
test('unrestricted spin',A==4,goal=z3.sat)
test('secondary root',A>0,B>0,8*C<A*B,D>0,D<A,D**3-A*D**2-B*D+C==0,8*D>=A)
test('stagger gap',A>0,8*D<A,B+D-C==A,8*(B-C)<=7*A)
test('inverse TT split',A>0,C!=0,(B-2*C)*A**2==(B+2*C)*A**2)
test('zero endpoint split with 2 orbits',A==1,B==8,8*A-B==0,goal=z3.sat)
# Tail for q² coefficient of any unit-normalized probe
w=F(7168,10**16)
r=5050*w
def scale(j):return 24*2*24*(4*j+1)**4*(j+2)**2*986912
assert F(scale(4),scale(3))<10
tail=scale(4)*r**4/(1-10*r)
print('radius, tail per slope',float(1/r),float(tail))
assert tail<1
for mode,(e0,k,l) in enumerate([(20,F(-736512,25),F(-65024,15)),(0,F(768,25),F(2752,75))]):
    for power in (16,25):
        g=F(1,10**power)
        rr=5050*7168*g
        error=scale(4)*rr**4/(1-10*rr)
        e=e0+g**2*(k+l)
        print('mode, exponent, fifth, abs error per slope',mode,power,float(e),float(error))
        if mode==0 or power==25:assert e>error
