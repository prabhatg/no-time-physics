"""Symbolic real checks complement the cleared algebra and exact boxes."""
from z3 import *
def test(name,*h,expect=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*h);v=s.check()
    print(name,v);assert v==expect
# Complete independent coefficients for all multiaffine monomials.
p=[Real("c%d"%m) for m in range(16)]
def flip(m,i):
    if (m>>i) & 1 != (m>>(i+1)) & 1:return m^(3<<i)
    return m
test('adjacent swaps',*[p[m]==p[flip(m,i)] for i in range(3) for m in range(16)],
     Or(*[p[m]!=p[(1<<m.bit_count())-1] for m in range(16)]))
a,b,c,k,l,t,x,y,z,s,u,v,h,r,g=Reals('a b c k l t x y z s u v h r g')
E=x*y+x*z+y*z
D=k*E+l*x*y*z
test('third-order stencil', k*(t*E+x*y*z)+l*t*x*y*z!=k*x*y*z+t*D)
test('time bond necessary',k*16>=0,48*k+64*l>=0,Or(k<0,3*k+4*l<0))
test('time bond sufficient',x>=0,x<=4,y>=0,y<=4,z>=0,z<=4,k>=0,3*k+4*l>=0,D<0)
test('rest and slope',t<0,a==0,a+b*t==0,b+c*t==0,Or(a!=0,b!=0,c!=0))
test('all axial',y==0,z==0,t*D+k*x*y*z!=0)
test('diagonal lower pole',z==0,t<0,x>0,y>0,k>0,t*D>=0)
test('two extra directions',x>0,y>0,z>0,t<0,k*t*x*y==0,
     t*D+k*x*y*z==0,Or(k!=0,l!=0))
test('only planar leaves body rival',k==0,l==1,x==1,y==1,z==1,t==-1,t*D<0,expect=sat)
# Merging an auxiliary field with a source of bare response B:
# C=B+B^2/(A-B). Its numerator at a pole is B^2 and its denominator is A-B.
test('visible positive numerator',a==b,b>0,a*b<=0)
test('bubble monotonic',t>v,u>t,s>0,s*(u-v)<=s*(u-t))
test('slope sign',a>0,k>0,x>0,y>0,a+2*k*x*y<=0)
test('no quartic correction from cubes',t<=0,-t<=s,x>=0,x<=s,y>=0,y<=s,
     k>0,s>0,-k*t*x*y>k*s*s*s)
