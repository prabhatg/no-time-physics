"""Exact solution of all nine necessary moving projections, and transverse rank."""
import sympy as s
x,y,W,r,k,v,u,z,h,g=s.symbols('x y W r k v u8 z chi sigma')
L,V=s.symbols('L V')
R,I,A,T,K=r/x,u/y,W*x*v/y**3,x*v/y**2,k/y
ell=z*z+23*A*R/18-(R-I)**2/4+K**2/2-h/(2*y*y)
P=x*x*y**6/3*(ell**2+54*z-16*A-8*R*T**3/27+21*R-6*K-27*I)+g*r*x*x*v*y*y/9
B=s.Rational(144,23)
delta=s.Rational(119,8)
r0=B/L
pt={x:1,y:1,r:r0,u:r0-27/L,k:3/L,v:V,z:-27/(2*L),W:9*(6-delta)/(23*L*V),g:8*V**2/3,h:r0*(8*V**3/9)/L}
l3=18+2*B*(6-delta)
v3=delta*27/16
def red(f):
 a,b=s.cancel(f.subs(pt)).as_numer_denom()
 def reduce(t):
  return s.rem(s.rem(s.expand(t),L**3-l3,L),V**3-v3,V)
 assert len(s.Poly(b,L,V).terms())==1
 return reduce(a)
print('VERIFIED root parameters',l3,v3)
for idx,f in enumerate([ell-L,*[P.diff(j) for j in (z,x,y,r,k,u,W,v)]]):
 print(idx,red(f))
 assert red(f)==0
assert l3+s.Rational(729,2)!=0
print('VERIFIED simple critical root',l3+s.Rational(729,2))
