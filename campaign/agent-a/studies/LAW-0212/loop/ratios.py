from flint import arb as A,ctx
ctx.prec=160
p=A.pi()
a=1/A('137.036')
f=(p*p-A(29)/3)/(p*p-9)
z=A(8)/27
assert z>f>0
print('mean product',f.str(15))
for name,c in [('Dirac',A(11)/90),('scalar',A(1)/45),('group',A(1)/6)]:
    print(name,'A coefficient',(-2*c*f).str(15))
    for m in [A(10),A('125e9')/A('510998.95069')]:
        t=-2*c*a/(p*m**4)
        width=t*f
        center=t*(z-f)
        assert width<center<0
        print('mass ratio, width, normalized center, rival width',*[x.str(12) for x in (m,width,center,width/4)])
from z3 import Reals, Solver, unsat, sat
q=Reals('q1 q2 q3 q4')
for kind in [0,1,2]:
    solver=Solver()
    w=sum(y*y*y*y for y in q)
    if kind==0:
        solver.add(sum(y*y for y in q)==0,w!=0)
    elif kind==1:
        solver.add(sum(y*y for y in q)==1, (w<1/4)|(w>1))
    else:
        solver.add(sum(y*y for y in q)==1, w==1/4)
    result=solver.check()
    print('fourth moment',kind,result)
    assert result==(sat if kind==2 else unsat)
