"""Exact design construction. All arrays and polynomial identities stay rational."""
import argparse
import json
from pathlib import Path
import sympy as s
BASE=Path(__file__).resolve().parent
ks=json.loads((BASE/"design.json").read_text())["stages"]
h=s.Rational(2,5)+s.I*s.Rational(2,15)
parity=s.Rational(2,7)
values=list(map(s.expand_complex,[h**k for k in ks]))
constraints=s.Matrix([[1]*len(ks),ks,[s.re(x) for x in values],[s.im(x) for x in values],
                      [parity**k for k in ks]])
assert constraints.rank()==5
w=constraints.nullspace()[0]
w=w/w[-1]
w=w/sum(e for e in w if e>0)
a=s.Matrix([max(x,0) for x in w])
b=s.Matrix([max(-x,0) for x in w])
assert sum(a)==sum(b)==1 and constraints*(a-b)==s.zeros(5,1)
def unpack(v):
    return [str(x) for x in v]
out={"stage_counts":ks,"A_fraction":unpack(a),"B_fraction":unpack(b),"common_moments":unpack(constraints*a),
     "exact_constraint_difference":unpack(constraints*(a-b)),"positive_mass":str(sum(a)),"negative_mass":str(sum(b))}
p=argparse.ArgumentParser()
p.add_argument("--out",type=Path,required=True)
p.parse_args().out.write_text(json.dumps(out,indent=2)+"\n")
