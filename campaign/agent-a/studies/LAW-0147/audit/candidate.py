"""Solve the cubic trace system on the selected 3-dimensional slice."""
import sympy as s
from pathlib import Path
from collections import defaultdict
x,y,z=s.symbols("x y z")
p=defaultdict(int)
c={16:x,21:y,24:z}
for line in Path('branches/cubic0111.csv').read_text().splitlines():
    b,i,j,k,t=map(s.Rational,line.split())
    p[b]+=t*c.get(i,0)*c.get(j,0)*c.get(k,0)
p={int(b):s.factor(v) for b,v in p.items() if v}
print("x=s16, y=s21, z=s24, nonzero cubic traces",p)
assert set(p)=={1,22}
assert all(s.expand(v.subs(y,3*z))==0 for v in p.values())
assert s.expand(p[22]-s.Rational(2,3)*x**2*(y-3*z))==0
print("For x z nonzero, y=3z is necessary and sufficient through cubic order.")
