"""Adversarial test. This is an invented scalar, NOT a cochain calculation."""
import sympy as s
u0,u6,u8,W,r,k,x,v,y,p,eta,z=s.symbols('u0 u6 u8 W r k x v y a20 eta z')
R,I,K,D,A,V=r/x,u8/y,k/y,u6/y,W*x*v/y**3,x*v/y**2
p0=23*A*R/18-(R-I)**2/4+K**2/2
C=p0**2-16*A-8*R*V**3/27+21*R-6*K-27*I-54*D**2/5
P=x**2*y**6/3*(z**4+2*p0*z**2+54*z+C)
separator=lambda f: s.factor(v*f.diff(v)-W*f.diff(W))
assert separator(P)==-8*r*x**4*v**3/27
# W stands for (a11-a9)/2. On the chart a9=-a11, p=4xv/(3y).
# eta is the Y1 velocity. Factor swap this entire perturbation to cover 34-1.
toy=(-53*W*eta**2*k*v**4/243+133*eta**4*k**2*r*x/216
     -121*eta**4*k*r**2*y/216-eta**2*k**4*r*x/72
     +eta**2*r**2*x*v*p**2/108+181*eta**2*r**2*y**4/144)
weights={W:(2,0,2,2,0),r:(2,0,2,2,1),k:(0,2,2,2,0),x:(1,0,1,1,1),
         v:(1,0,1,1,2),y:(2,2,1,1,0),p:(0,1,1,1,0),eta:(0,2,2,2,0)}
for exponents,_ in s.Poly(toy,*weights).terms():
    m=dict(zip(weights,exponents))
    assert sum(exponents)==8 and 2<=m[eta]<=4
    assert sum(m[i] for i in (W,k,y,p))%2==0
    assert sum(m[i] for i in (W,r,k,v,p))>=2
    assert sum(m[i] for i in (W,k,v,y,p))>=2
    assert sum(m[i] for i in (W,r,k,x,y,p))>=2
    assert tuple(sum(m[i]*weights[i][j] for i in weights)%3 for j in range(5))==(0,0,0,0,2)
T=toy.subs(p,4*x*v/(3*y))
pt={u0:0,u6:0,u8:0,W:0,r:6,k:3,x:1,v:3,y:1,eta:1,z:-3}
def check(f):
    return [a.subs(pt) for a in [f]+[f.diff(i) for i in pt]]
assert check(P+T)==[0]*12
assert separator(P).subs(pt)==-48 and separator(T).subs(pt)==48
print("VERIFIED toy values ordered by scalar then derivatives in",list(pt))
print("VERIFIED fixed input",check(P))
print("VERIFIED toy addition",check(T))
print("VERIFIED fixed separator",separator(P).subs(pt),"toy addition",separator(T).subs(pt))
print("REFUTED inference from five weights, parity and chart stationarity alone")
print("UNRESOLVED cochain coefficients. No jet or vacuum inferred.")
