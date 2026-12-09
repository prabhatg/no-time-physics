"""Exact finite two-kick shear identities in the polynomial ring Q[a,b]."""
from pathlib import Path
import sympy as sp
a,b,q=sp.symbols("a b q")
def loop(x):
    A=sp.Matrix([[1,x],[0,1]])
    B=sp.Matrix([[1,0],[x,1]])
    return sp.simplify(B.inv()*A.inv()*B*A)
single=loop(q)
assert single == sp.Matrix([[1-q*q,-q**3],[q**3,1+q*q+q**4]])
two=(loop(b)*loop(a)).applyfunc(sp.expand)
skew=sp.factor(two[1,0]+two[0,1])
assert sp.Poly(skew + a*a*b*b*(a-b)*(a*b-2),a,b).is_zero
assert sp.Poly(two.det()-1,a,b).is_zero
Path("identity.txt").write_text("Exact symbolic polynomial identities in two commuting real parameters\n"
    "Single-loop row 1: 1-q^2, -q^3\nSingle-loop row 2: q^3, 1+q^2+q^4\n"
    "Two loops with strengths a then b: area=1; transverse corner sum=-a^2 b^2(a-b)(a*b-2)\n")
