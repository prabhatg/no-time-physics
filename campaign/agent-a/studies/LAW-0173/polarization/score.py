"""Conserved scalar stress. Natural units, real fields, four dimensions."""
import sympy as sp
import z3
from flint import arb, ctx

Q = sp.Rational
ctx.prec = 160
s, m, x, u, v = sp.symbols('s m x u v', positive=True)
p2 = (s-4*m**2)/4
azimuth = sp.integrate(sp.sin(v)**2*sp.cos(v)**2,(v,0,2*sp.pi))
angular = sp.integrate((1-u**2)**2,(u,-1,1))*azimuth/(4*sp.pi)
assert angular == Q(1,15)
beta = sp.sqrt(1-4*m**2/s)
rho = 4*p2**2*angular * beta/(2*8*sp.pi*2*sp.pi)
assert sp.simplify(rho-s**2*beta**5/(1920*sp.pi**2)) == 0
assert rho.subs(s,4*m**2)==0
# x = squared Euclidean momentum. Remove all polynomials through x^2.
assert sp.integrate(sp.diff(s**2/(s+x),x,3),(s,0,sp.oo))==-2/x
print("VERIFIED rho_xy(s)/(beta^5 s^2)", (1/(1920*arb.pi()**2)).str(16))
print("VERIFIED x*C'''(x) per scalar", (-1/(960*arb.pi()**2)).str(16))
# a, b, c are the squared lengths of the triangle sides.
a,b,c = sp.symbols('a b c',positive=True)
def lap(F,A,B,C):
    return sp.factor(8*(sp.diff(F,A)+sp.diff(F,B)) +
         4*(A*sp.diff(F,A,2)+B*sp.diff(F,B,2)+(A+B-C)*sp.diff(F,A,B)))
raw = 1/(a*b*c)
for args in [(a,c,b),(a,b,c),(b,c,a)]:
    raw = lap(raw,*args)
tr3 = -raw.subs({a:1,b:1,c:1})
tr2 = lap(lap(1/a**2,a,c,b),a,b,c).subs(a,1)/2
assert tr3 != 0 and tr2 == 96
print("VERIFIED trace 2,3 per minimal field with unit distances, powers of (4 pi^2)^-1 removed:",tr2,tr3)
def moments(W):
    assert all(0<=w<=1 for w in W)
    return tuple(sum(sp.Rational(w)**k for w in W) for k in range(4))
A,B,C,D = [moments(W) for W in [(1,0),(Q(4,5),Q(3,5)),(0,Q(3,4),Q(3,4)),(1,Q(1,4),Q(1,4))]]
assert moments([0])==(1,0,0,0)
for name, vals in zip("ABCD",(A,B,C,D)):
    print("VERIFIED",name,"moments",*vals,"M^2/Lambda^2", (arb(str(vals[1]))/(96*arb.pi()**2)).str(16))
for p,q in [(A,B),(C,D)]:
    assert p[0::2]==q[0::2]
    print("CONDITIONAL second/first force, vacuum tensor, sourced tensor, separated trace 3:",
          p[1]/q[1], p[1]/q[1], (p[1]/q[1])**2, q[3]/p[3])
assert A[1]!=B[1] and C[1]==D[1] and C[3]!=D[3]

# N species with 0<=w<=1, fixed sum w^2. Test sharp two-species bounds and
# three-species ambiguity at fixed first AND second moments.
w,z,h = z3.Reals("w z h")
def check(name,cond,target=z3.unsat):
    S=z3.SolverFor("QF_NRA")
    S.add(w>=0,w<=1,z>=0,z<=1,h>=0,h<=1,*cond)
    r=S.check()
    print("VERIFIED",name,r)
    assert r==target
check("lower",[w*w+z*z==1,w+z<1])
check("upper",[w*w+z*z==1,(w+z)**2>2])
check("upper equality",[w*w+z*z==1,(w+z)**2==2],z3.sat)
base=[2*(w+z+h)==3,8*(w*w+z*z+h*h)==9]
cube=w**3+z**3+h**3
check("low cubic",base+[32*cube==27],z3.sat)
check("high cubic",base+[32*cube==33],z3.sat)
check("fixed sum low",base+[32*cube<27])
check("fixed sum high",base+[32*cube>33])
