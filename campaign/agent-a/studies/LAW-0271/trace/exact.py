"""Matched records of two classical fields on the fine torus."""
from z3 import Reals, RealVal as V, SolverFor, sat, unsat, Or, And
from flint import arb as A,ctx
ctx.prec=160

def query(name,clauses,expect):
    s=SolverFor('QF_NRA')
    s.set(timeout=30000)
    s.add(*clauses)
    ok=s.check()
    print(name,ok)
    assert ok==expect
x,y,w,r,T=Reals('x y w r T')
j=Reals('j')[0]
i=V('-.00210184722')
e=V('.5')
U=(1-r**4)**2
R=e*j*w
B=e-U-R
a=-2*(R+B)+4*U
b=-2*R+2*B+4*U
c=[j==V('.2210400886'),x*x==2,x>0,y*y==2-x,y>0,w*w==1+9*(2-y)/4,w>0,
   2*(U-16*(r-1)**2)==i,r>V('.965'),r<V('.98')]
query('nonempty_calibration',c,sat)
box=[c[0], w>V('1.94'),w<V('1.95'),r>V('.965'),r<V('.98')]
query('frequency_enclosure',c[1:7]+[Or(w<=V('1.94'),w>=V('1.95'))],unsat)
query('impossible_bad_sign_or_impossible_link',box+[Or(a>=0,b<=0,B<=0,B>=72*r*r)],unsat)
query('velocity_box_negative',box+[B>0,T==a,T<0],sat)
query('gradient_box_positive',box+[B>0,T==b,T>0],sat)
query('pure_angular_kinetic_zero_count',[r==1,R==0,j==0,w>1,U==0,B==e,a<0],sat)
# Last case removes the fixed-count/fixed-frequency calibration.
def val(v):return v.str(11)
lo=A('.965');hi=A('.98')
def sign(r):return 2*((1-r**4)**2-16*(1-r)**2)+A('.00210184722')
assert sign(lo)<0<sign(hi)
for _ in range(70):
    mid=(lo+hi)/2
    if sign(mid)<0:lo=mid
    else:hi=mid
assert sign(lo)<0<sign(hi)
r=lo.union(hi)
w=(1+9*(2-(2-A(2).sqrt()).sqrt())/4).sqrt()
U=(1-r**4)**2
R=A('.2210400886')*w/2
B=A('.5')-U-R
a=-2*(R+B)+4*U
b=-2*R+2*B+4*U
print('r frequency radial angular potential normalized_A normalized_B',*[val(k) for k in (r,w,R,B,U,2*a,2*b)])
assert 0<B<72*r*r and a<0<b
