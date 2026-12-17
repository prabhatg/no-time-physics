"""Hypothetical sudden conversion on each specified time slice."""
from flint import arb as A,ctx
ctx.prec=140
def stress(F,g):
    return A(43)/7*(A('10.75')/A(g)).root(3)*F/(1-F)
print('case period assignment hidden visible_entropy_ratio dNeff_106 dNeff_405')
for row in open('epochs.dat'):
    if row.startswith('#'):continue
    case,t,_,_,B,X,*_=row.split()
    if int(case) not in [1,5,9,10,11,12] or int(t) not in [8,12,24]:continue
    # Bound printed rounding by an absolute radius for the two fractions.
    B=A(B,'5.1e-9');X=A(X,'5.1e-9')
    for tag,F in [('bp',B),('bp+X',B+X)]:
        if F<1 and F>0:
            print(case,t,tag,*[v.str(7) for v in [F,((1-F)**3).root(4),stress(F,'106.75'),stress(F,405)]])
        else:
            assert F<1.e-6
            print(case,t,tag,'<1e-6')
for g in ['106.75',405]:
    K=stress(A('.5'),g)
    print('fraction for trial .2',g,(A('.2')/(K+A('.2'))).str(9))
