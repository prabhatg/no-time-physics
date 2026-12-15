import z3 as z
import flint
from flint import arb,ctx
print('z3',z.get_version_string(),'flint',flint.__version__)
ctx.prec=128
x=1/(2*arb.pi())
R=x.expint(1)*x.exp()
print("minimum -2C/D0",R)
assert R>arb("1.65")
def test(name,formula,target=z.unsat):
    s=z.Solver()
    s.set(timeout=5000)
    s.add(formula)
    answer=s.check()
    print(name,answer)
    assert answer==target
    if target==z.sat:
        m=s.model()
        first=[m.eval(i).as_long() for i in (a,b)]
        second=[m.eval(i).as_long() for i in (c,d)]
        print(first,second)
        assert sum(first)==sum(second) and sorted(first)!=sorted(second)
D,C=z.Reals("D C")
test("heat and contact 1 percent",z.And(D>=.99,D<=1.01,-2*C>=1.65*D,-2*C>=.99,-2*C<=1.01))
test("heat and W 1 percent",z.And(D>=.99,D<=1.01,-2*C>=1.65*D,2+12*C>=-4.04,2+12*C<=-3.96))
a,b,c,d=z.Ints("a b c d")
test("lost flux under pairing",z.And(*(z.And(-1<=i,i<=1) for i in [a,b,c,d]),a+b==c+d,a<b,c==d),z.sat)
test("retain difference restores flux",z.And(a+b==c+d,a-b==c-d,z.Or(a!=c,b!=d)))
