from flint import arb as A,ctx
import z3 as z
ctx.prec=220
n=A(1)
d=A(1)/20
pi=A.pi()
# Real and imaginary multiplier bounds for L=1.
even=A(1)/6+A(3)/2
odd=A(3)/2+A(1)/48+1
controls=[
 ('bare odd window R=2 exact variance', n-3*pi*d*4),
 ('spacelike even window R=exp(20) variance upper',n-2*pi*d*((-A(3)/4).exp()/(1+A(2).sqrt())*20-A(1)/4)),
 ('symmetric multiplier lower',n-pi*d*even),
 ('timelike multiplier lower',n-pi*d*(even+odd)),
]
for i,(label,c) in enumerate(controls):
    print(label,c.str(12))
    if i<2:assert c<0
    else:assert c>A(1)/4
def test(label,result,*args):
    s=z.Solver()
    s.add(*args)
    y=s.check()
    print(label,y)
    assert y==result
# Positive pair density with unit-width uniform deficits on each side.
D,U,V=z.Reals('D U V')
base=[D==z.Q(1,20),U>=0,V>=0,U<=1,V<=1,D-U-V==0]
test('spacelike only after both sum rules',z.unsat,*base,V-U<=0,U==0)
test('timelike only after both sum rules',z.sat,*base,V-U<=0,V==0)
test('symmetric after both sum rules',z.sat,*base,V-U<=0,U==V)
# Counts must have variance at least fractional_part(m) * (1-fractional_part(m)).
m,q,f=z.Reals('m q f')
test('bad small-window variance',z.unsat,m>=0,m<1,q>=m-m*m,q<m*(1-m))
test('bad large-window variance',z.unsat,m>=1,q>=m/4,0<=f,f<1,q<f*(1-f))
import sympy as sy
u,x=sy.symbols('u x')
weight=u*(1-3*x*u/4+x**3*u**3/16)
odd=sy.integrate(weight*(1-3*u/2),(u,0,1))+sy.integrate(weight*(u/2-1),(u,1,2))
assert sy.expand(odd +x**3/16-3*x/8+sy.Rational(1,3))==0
print('cylinder integral',odd)
assert (x*x*odd).subs(x,sy.Rational(2,3))==-sy.Rational(11,243)
print('gap bound dG/n, nG^2', (243/(11*pi)).str(12), (6*(1+A(7)/30*243/11)/pi).str(12))
