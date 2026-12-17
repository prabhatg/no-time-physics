import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from hierarchy import *
from cuts import calc,cut
ctx.prec=540
groups=[(3*i,j) for i,j in family]
delta=A(16)/17
def root(goal):
    anchor=A('1e-24')
    z=optimize(anchor,groups)[1]
    center=(anchor*((z-goal)/32).exp()).mid()
    l=center*(1-A('1e-16'))
    h=center*(1+A('1e-16'))
    gl,zl,_=optimize(l,groups)
    gh,zh,_=optimize(h,groups)
    assert zl>goal>zh
    m=l.union(h)
    pr('Z m m/MP multiplier margins',goal,m,m/MP,gl.union(gh),zl-goal,goal-zh)
    return m,gl.union(gh)
m,g=root(target)
root(target*delta)
e2=16*A.pi()**2/target
pr('e2 e2D0 ratio_old budget_kept',e2,e2*65/16,z0/target,delta)
us=cut(top,g)
a=4*m*m
endpoints=[(n,A(j)/9,a+12*A(j)/9/g) for n,j in groups]
