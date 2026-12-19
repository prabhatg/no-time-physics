from fractions import Fraction as Q
from pathlib import Path
a=Q(11,14)
tensor=[(Q(4,9),Q(1,8)),(Q(2,5),Q(7,12)),(Q(1,3),Q(5,2)),(Q(4,11),Q(21,4))]
scalar=[(Q(2,7),Q(1,6)),(Q(3,8),Q(1,4)),(Q(4,9),Q(7,6)),(Q(5,12),Q(8))]
Cg=(Q(-2,13),Q(1,6))
Ch=(Q(1,8),Q(-1,7))
assert a>=Q(1,2)
for spec in (tensor,scalar):
    assert 2<=len(spec)<=6 and sum(w for w,b in spec)<=2
    assert all(w>0 and Q(1,8)<=b<=8 for w,b in spec)
for pair in (Cg,Ch): assert all(abs(v)<=Q(1,5) for v in pair)
def f(spec,x):
    return sum(w*x/(x+b) for w,b in spec)
def poly(pair,x):
    return pair[0]*x+pair[1]*x*x
def lines():
    for i in range(6):
        x=Q(1,2**i)
        G=a+f(tensor,x)+f(scalar,x)+poly(Cg,x)
        H=a+Q(3,4)*f(tensor,x)+poly(Ch,x)
        yield ' '.join(f'{v.numerator}/{v.denominator}' for v in (x,G,H))+'\n'
if __name__=='__main__':
    Path('blind.dat').write_text(''.join(lines()))
