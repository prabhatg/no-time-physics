"""Probe principal forms on fixed timelike radiation backgrounds."""
import sympy as s
import z3 as z
from fractions import Fraction as F
eta=s.diag(-1,1,1,1)
a0,ax,ay,az,w,x,y,z0,g,h,c,d,t=s.symbols('a0 ax ay az w x y z g h c d t',real=True)
A=s.Matrix([a0,ax,ay,az])
def quadratic(k):
    k=s.Matrix(k)
    f=k*A.T-A*k.T
    def sq(m):
        return (m*eta*m.T)[0]
    return s.expand(-(f.T*eta*f*eta).trace()/2+g*(1+t)*sq(f[0,:])+h*t*sq(f[1,:]))
e=1+g*(1+t)
m=1-h*t
k=e-h*t
E=s.diag(k,e,e)
B=s.diag(1,m,m)
av=s.Matrix([ax,ay,az])
p=s.Matrix([x,y,z0])
ev=w*av+a0*p
bv=p.cross(av)
assert s.expand(quadratic([-w,x,y,z0])-(ev.T*E*ev-bv.T*B*bv)[0])==0
print("Maxwell transverse eigenvalues at unit k along y")
print(k*w**2-m,e*w**2-1)
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
T=1+c*(1+t)
X=1-d*t
W=T*w*s.eye(2)-X*x*pauli[0]-y*pauli[1]-z0*pauli[2]
assert s.expand(W.det()-T**2*w**2+X**2*x**2+y**2+z0**2)==0
print('Weyl axes',X,T)
def test(label,*conds,want=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.set(timeout=8000)
    solver.add(*conds)
    result=solver.check()
    print(label,result)
    assert result==want
g,h,c,d,t,x,y,u,v=z.Reals('g h c d t x y u v')
e=1+g*(1+t)
m=1-h*t
k=e-h*t
T=1+c*(1+t)
X=1-d*t
EM=[g>=0,h<=0,g+h>=0]
WE=[c>=0,d<=c,d>=-c]
test('electric zero or negative',g<0,t>0,g*t==-2,e>0)
test('negative spatial coefficient',h>0,t>0,h*t==2,m>=0)
test('unbounded faster direction',g>=0,g+h<0,t>0,(-g-h)*t==2*(1+g),m<=e)
test('energy and light bound',*EM,t>=0,z.Or(m<1,e<m,k<e))
test('electric with unequal dyads',*EM,g>0,h<0,want=z.sat)
test('equal dyad coefficient forced zero',*EM,g==h,g!=0)
test('Weyl negative time coefficient',c<0,t>0,c*t==-2,T>0)
test('Weyl positive slope beyond cone',c>=0,d>c,t>0,(d-c)*t==3+c,X>=-T)
test('Weyl negative slope beyond cone',c>=0,d< -c,t>0,(-d-c)*t==3+c,X<=T)
test('Weyl positive time form in every boosted frame',*WE,t>=0,x*x+y*y<1,T*T<=X*X*x*x+y*y)
test('spatial degeneracy allowed',*WE,c==d,c>0,t>0,X==0,want=z.sat)
test('no degeneracy for nonpositive d',*WE,d<=0,t>=0,X<=0)
test('common transverse cone at two tilts',*EM,*WE,
     m*e==k,t==1,e==T*T,1+g==(1+c)**2,z.Or(g!=0,h!=0,c!=0,d!=0))
test('paired cone at just one tilt',*EM,*WE,h==0,d==0,g==3,c==1,1+g==(1+c)**2,want=z.sat)
test('cone matching with flow dependent coupling',c>=0,t>=0,d==0,h==0,g==2*c+c*c*(1+t),z.Or(e!=T*T,m!=1,X!=1,k!=e))
test('shared connection light bracket',x>0,y>x,u>0,v>0,(u*x+v*y)/(u/x+v/y)<=x*x)
test('shared connection light bracket upper',x>0,y>x,u>0,v>0,(u*x+v*y)/(u/x+v/y)>=y*y)
test('unrestricted group copies',x>0,y>0,x!=y,u==v,u>0,(u*x+v*y)==(u/x+v/y)*x*y,want=z.sat)
print('g,h,c,d,tilt, Maxwell x z squared, Weyl longitudinal transverse squared')
for g,h,c,d,t in [(1,1,1,1,2),(1,-1,1,-1,2),(3,0,1,0,0),(3,0,1,0,1),(4,0,1,0,1)]:
    e=1+g*(1+t)
    T=1+c*(1+t)
    print(g,h,c,d,t,F(1-h*t,e-h*t),F(1,e),F((1-d*t)**2,T**2),F(1,T**2))
N,generations=s.symbols('N nf',integer=True,positive=True)
Q,U,D,L,E=1,-(N+1),N-1,-N,2*N
tests=[2*Q+U+D,N*Q+L,N*(2*Q+U+D)+2*L+E,
       N*(2*Q**3+U**3+D**3)+2*L**3+E**3]
assert all(s.expand(t*generations)==0 for t in tests)
print("mixed gauge, gravity, cubic",*[s.expand(t*generations) for t in tests])
for col,ng in [(3,1),(3,3),(5,2)]:
    assert ng*(col+1)%2==0
    print('colour, generations, doublets',col,ng,ng*(col+1))
for charges in [(1,1,-2),(-9,-5,-1,7,8)]:
    print('left charges, sum, cubic',charges,sum(charges),sum(i**3 for i in charges))
