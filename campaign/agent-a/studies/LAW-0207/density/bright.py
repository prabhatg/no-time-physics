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
    l=center*(1-A('1e-12'))
    h=center*(1+A('1e-12'))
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
pr('light endpoints',*[u for _,_,u in endpoints])
for t,w in [(A(1)/4,A(1)),(A(1),A(1)/16)]:
    assert all(abs(u-t)>0 for _,_,u in endpoints)
    J=sum(2*r*n*(1-a/t).sqrt() for n,r,u in endpoints if u>t)
    pr('mass^2 and induced width fraction',t,A.pi()*w*delta*J/target)
for Q in [A(1)/4,A(1),A(4),A(16)]:
    T=calc(us,lambda t,T,J:J/(t+Q))
    for n,r,u in endpoints:
        b=(1-a/u).sqrt()
        h=(1+a/Q).sqrt()
        T+=n*4*r*(b.atanh()-h*(b/h).atanh())
    D=1/(Q+A(1)/4)+1/(16*(Q+1))
    loss=Q*D*delta*(target-T)/target
    assert loss>1/A(101) and loss<1
    pr('Q z_retained H D_dressed/D',Q,T*delta,loss,1/(1-loss))
