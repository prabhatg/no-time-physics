"""Independent projective Chern formula and rival for 0143."""
import sympy as s
r,a,b=s.symbols('r a b',positive=True)
x,y=s.symbols('x y',positive=True)
u=s.Matrix([r,1])
D=r*r+r+1
G=-s.hessian(s.log(x*y*(x+y)),[x,y]).subs({x:r,y:1})
v=(G.inv()-u*u.T/3)*s.Matrix([a,b])/(a*r+b)
F=s.factor(3*(v.T*G*v)[0])
S=s.factor(-3*(v[0]/r-v[1]))
Z=(a*r*r+2*(a-b)*r-b)/(a*r+b)
assert s.cancel(F-Z**2/(2*D))==s.cancel(S+3*(r+1)*Z/(2*D))==0
gap=s.factor(F.subs({a:24,b:60})-F.subs({a:36,b:36}))
assert s.cancel(gap+9*r*(r-2)*(4*r+5)/(2*(2*r+5)**2*D))==0
print('rival gap',gap)
for A,B in [(36,36),(12,12),(24,60),(36,24)]:
    fu,su=[w.subs({r:2,a:A,b:B}) for w in [F,S]]
    print(A,B,fu,su,'elimination residual',su**2-3*fu*(2-fu))
