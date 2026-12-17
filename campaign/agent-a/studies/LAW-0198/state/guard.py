from z3 import *
import sympy as sp
x,y,z,b,h,k=Reals('x y z b h k')
def prove(name,*premises):
    s=SolverFor('QF_NRA')
    s.add(*premises)
    out=s.check()
    assert out==unsat
    print(name,out)
prove('resolvent',4*(x*x+y*y)<=9,z>=Q(99,10),z*(2+x)<=2*((2+x)**2+y*y))
prove('vacuum floor',0<=x,x<=Q(1,4),b>=0,(1-x)*b<=x,y>=1-b,0<z,z<=4,18*y*y<2*z)
prove('Wick floor',18*x>=1,18*y>=1,324*x*y<1)
prove('backward cancellation',k>0,b>=k,h>=k,b*h<=0)
prove('signed oscillator',x*x+z*y==1, h!=0, (x*h)**2+y*h*z*h!=h*h)
# Exact one oscillator sampled six times at phases π/3.
r=(1+sp.I*sp.sqrt(3))/2
v=sp.Matrix([sp.expand(r**j) for j in range(6)])
w=v*v.H/2
for g in (w,w.multiply_elementwise(w)):
    assert sp.expand(sp.trace(g))>0
    assert (g*g.conjugate()).applyfunc(sp.expand)==sp.zeros(6)
print('elementary and doubled oscillator splits exact')
table=[list(map(int,s.split())) for s in open('orders.log').readlines()[1:]]
assert len(table)==8
pos=0
for row in table:
    assert len(row)==13 and row[5]>300000000 and row[6]-row[5]==1
    for l,u in zip(row[7::2],row[8::2]):
        assert u-l==1 and (u < -10**6 or l > 10**6)
        pos+=int(l>0)
print('surplus',pos,'deficit',24-pos)
# The two-layer witness uses identical graph dynamics and different calibrated probes.
row=next(r for r in table if r[:2]==[4,512])
assert row[7]>0 and row[12]<0
prove('common nonnegative charge multiplier',x>0,y>0,z>x,0<h,h<y,b>=0,b*z==x,b*h==y)
