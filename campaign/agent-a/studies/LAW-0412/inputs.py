"""Exact rational domain and Z3 scalar consequences. No numerical 6x6 inference."""
import z3 as z
from fractions import Fraction as F
from physbound411 import rows
from data import raw,err,units
def check(label,*facts):
    q=z.Solver()
    q.add(*facts)
    result=q.check()
    print(label,result)
    assert result==z.unsat

# Cross-check all hand-copied corners against data.py with decimal inputs.
def val(i,j,k):
    return (F(str(raw[i,j]))+k*F(str(err[i,j])))*F(format(units[i],".0e"))
assert 13**20<10**23
for j,row in enumerate(rows):
    assert row==[val(i,j,k)*10**8 for i,k in zip([0,1,2,3,4,5,12],[-5,5,5,-5,5,-5,5])]
    for i,h in zip([6,7,8],['.23117','.0488','.00456']):
        assert val(i,j,5)<=F(h)
assert F('.0488')**2+F('.00456')**2<F('.05')**2
assert F('3.002')*208*F('.05')<32
assert all(a>=b for l,r in zip(rows,rows[1:]) for a,b in zip(l,r))
X=F('.022')
assert 4*X/(1-X**2)<F('.089') and (3+X**2)/(1-X**2)<F('3.002')
def low(i):
    return min(val(i,0,-5),val(i,1,-5), (19*val(i,1,-5)+val(i,2,-5))/20)
c,t=low(3),low(5)
b,l=val(4,0,5),val(12,0,5)
v=F('174.1')
print('d1 d2 floor and upper norm',*[float(v*k) for k in
      (t-X*(l+b),c-X*(l+b),val(5,0,5)+X*(l+b))])
assert v*(t-X*(l+b))>96 and v*(c-X*(l+b))>F('.229')
assert v*(val(5,0,5)+X*(l+b))<117
assert v*3*X*(l+b)/4<F('.06')
