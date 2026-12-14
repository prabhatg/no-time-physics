"""Visible D flat direction and parameterized one-loop comparison."""
import sympy as s
import z3 as z
from math import log,exp,pi
from itertools import combinations
L=s.Matrix([[1,0,-3,0],[1,-2,3,0],[0,0,1,-1],[0,0,1,-1],[-2,2,-2,2]])
t=s.symbols('t:4')
K=12*sum(t[i]*t[j]*t[k] for i,j,k in combinations(range(4),3))
mu=L*s.Matrix([K.diff(x)/3 for x in t])
a=(s.sqrt(7)-2)/3
point={t[0]:a,t[1]:a,t[2]:1,t[3]:1}
assert not any(mu.subs(point).applyfunc(s.simplify))
assert L.rank()==3
J=mu.jacobian(t).extract([0,1,2],[0,1,2]).subs(point)
det=s.simplify(J.det())
assert det!=0
print('VERIFIED positive slope point',a,'determinant',det)
# convention mu + charge times norm^2 = 0, absorbing all common positive factors
v=-J.inv()*s.Matrix([0,1,0])
assert not any((mu.jacobian(t[:3]).subs(point)*v+s.Matrix([0,1,0,0,-1])).applyfunc(s.simplify))
print('VERIFIED tangent for small S25 squared norm',list(v.applyfunc(s.simplify)))
# Characteristic-zero no-mass rival and rank-one direction
for label,claims,ans in [
 ('flat metric at zero FI',[z.Real('u')>0,z.Real('u')==0],z.unsat),
 ('rank1 with second row zero and useful light up',[z.Real('x')!=0,z.Real('p')!=0,z.Real('p')*z.Real('x')==0],z.unsat)]:
 g=z.Solver()
 g.add(*claims)
 assert g.check()==ans
 print('Z3',label,ans)
# GUT-normalized hypercharge. Massless SM singlets and hidden SU(2) do not enter b_i.
def evolve(a,b,l):return tuple(x-y*l/(2*pi) for x,y in zip(a,b))
def fmt(a):return ' '.join('%.6f'%x for x in a)
low=(.6*.769*127.934,.231*127.934,1/.118)
start=evolve(low,(41/10,-19/6,-7),log(1000/91.19))
print('CONDITIONAL inverse couplings MZ',fmt(low),'1 TeV',fmt(start))
one=(33/5,1,-3);two=(36/5,2,-3)
for n,b in [(1,one),(2,two)]:
 x=2*pi*(start[0]-start[1])/(b[0]-b[1])
 y=evolve(start,b,x)
 print('CONDITIONAL pairs',n,'b',b,'M12/GeV %.6e'%(1e3*exp(x)),fmt(y),'residual %.6f'%(y[2]-y[0]))
# Solve the two coupling-difference constraints, two pairs below the intermediate scale.
def gaps(x):return s.Matrix([float(x[i]-x[i+1]) for i in range(2)])
p,q=(s.Matrix.hstack(gaps(two),gaps(one)).inv()*gaps(start)*2*pi)
assert p>0 and q>0
print('CONDITIONAL required extra threshold/GeV %.6e common/GeV %.6e'%(1e3*exp(p),1e3*exp(p+q)),fmt(evolve(evolve(start,two,p),one,q)))
for scale in [500,1000,2000,5000]:
 a=evolve(low,(41/10,-19/6,-7),log(scale/91.19))
 x,y=s.Matrix.hstack(gaps(two),gaps(one)).inv()*gaps(a)*2*pi
 print('CONDITIONAL SUSY/GeV',scale,'threshold/GeV %.6e common/GeV %.6e'%(scale*exp(x),scale*exp(x+y)))
