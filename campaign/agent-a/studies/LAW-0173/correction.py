import sympy as s
from flint import arb
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import pivot as m
x,M=s.symbols('x M',positive=True)
V=s.Function('V')(x)
H=V/(3*M**2)
D=H/(8*s.pi**2)
S=8*s.pi**2*M**2/H
eps=M**2*(V.diff(x)/V)**2/2
eta=M**2*V.diff(x,2)/V
assert s.simplify(D*S.diff(x,2)-(4*eps-eta))==0
r=m.e*(2+m.y)
print("corrected drift and fraction",r.str(14),(r/(2*m.e*m.S)).str(14))
for n in (1,2,3,4,73,76,118):
    print(n,"target per species at ℓ=1/M,√N/M, 14.4 proxy ratio", (m.c/n).str(10),m.c.str(10),(n*arb('14.4')/m.c).str(10))
print("one scalar fraction bound at species scale",(arb('24.934')/m.c).str(12))
