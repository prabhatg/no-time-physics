from flint import arb as A,ctx
from fractions import Fraction as F
import sympy as s
ctx.prec=160
t=s.symbols('t')
v=s.Rational(1,4)
P=(4*t-1)*(t-1)**2/(t*(t+v)**2*(t+1))
print("C(1/4,1/4) extra exact support witness",s.apart(P,t))
assert s.cancel(s.apart(P,t)-P)==0
def C(row):
    return sum(F(w)/(t+F(1,4))**2 for t,w in row)
tar=[(F(1,4),1),(1,F(1,16))]
alt=[(F(1,4),F(223,224)),(F(1,2),F(9,320)),(2,F(27,560))]
spl=[(F(1,4),1),(F(25,32),F(25,1024)),(F(39,32),F(39,1024))]
print("C derivative target, exact triple rival, split",C(tar),C(alt),C(spl))
assert C(tar)!=C(alt)
def force(row,L):
    y=A(0)
    for t,w in row:
        u=L*A(str(t)).sqrt()
        y+=A(str(w))*(1+u)*(-u).exp()
    return y
def tick(x):return int((x*10**12).floor().unique_fmpz())
print("L baseline, triple relative error, split relative error 1e-12")
for l in [1,2,4]:
    a,b,c=[force(row,l) for row in [tar,alt,spl]]
    print(l,tick(a),tick(b/a-1),tick(c/a-1))
    assert abs(c/a-1)<1/A(100)
