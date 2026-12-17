"""Static planar sector with symbols from compact.py, adapted from fluid/kernel.py."""
from flint import arb as R, arb_series as S,ctx
import compact as k
from itertools import product
def dot(x,y):
    return sum(s*t for s,t in zip(x,y))-sum(x)*sum(y)/2
def sources(l,A,B,M):
    F=[k.coeff(l,i,2,A,B) for i in range(4)]
    W=[A+B*l[1],A+B*l[0],R(0),R(0)]
    L=-sum(h*k.coeff(l,i,j,A,B) for (i,j),h in M.items())/2
    D=k.direct(l,2,A,B,M)
    return F,W,L,D,-B*M[0,1]/6
def action(r):
    b=[k.u,k.v]
    c=k.c
    s=[R(1),r]
    x=[b[i]*s[i] for i in [0,1]]
    A2=A3=P4=Q4=0
    hub=[]
    for i,u in enumerate(b):
        g=[k.a[i],k.z[i],u,u]
        vol=g[0]*g[1]*g[2]**2
        F,W,L,D,B3=sources([j-1 for j in g],k.A,k.B,k.H(4+4*i,k.rate[i]))
        A2+=s[i]**2*u**2/vol*(D+dot(F,F)/2)
        A3+=s[i]**3*u**4/vol*(B3-dot(F,W))
        P4+=s[i]**4*u**6/vol*dot(W,W)/2
        f,w,l,d,b3=sources([1/j-1 for j in g],k.C,k.E,k.hub)
        hub.append((f,w))
        assert abs(l-k.dual([1/j-1 for j in g],2,k.C,k.E,k.hub)*2/u)<R('.001')
        A2+=s[i]**2*(l*u/2+d)
        A3+=s[i]**3*(-l*u**2/3-4*u*d/3-b3)
    for i,j in product(range(2),repeat=2):
        f,w=hub[i]
        fj,wj=hub[j]
        d=c*dot(f,fj)/2
        A2+=s[i]*s[j]*d
        A3+=s[i]*s[j]*(c*s[j]*dot(f,wj)-2*d*(x[i]+x[j])/3)
        P4+=c*s[i]**2*s[j]**2*dot(w,wj)/2
        if i!=j:Q4-=d*s[i]*s[j]*(x[i]-x[j])**2/8
    return A2,A3,P4,Q4
def vectors(Z):
    # Two angular propagation polarizations. Angular 2 Hessian perturbation.
    b=k.u
    a=k.a[0]
    z=k.z[0]
    g=[a,z,b,b]
    vals=[]
    for j in (1,3):
        t=g[4-j]
        # J(2,t) and W(a,t)
        X=1+k.A*(b+t-2)+k.B*(b-1)*(t-1)
        Y=1+k.A*(a+t-2)+k.B*(a-1)*(t-1)
        cb2=b*b*(a+g[j])*Y/(a*a*(b+g[j])*X)
        dt=b*b*(k.A+k.B*(t-1))/(X*Z.sqrt())
        ds=b*b/((b+g[j])*Z.sqrt())
        assert X>0 and Y>0 and cb2>0
        vals.append((X,Y,cb2,dt,cb2*ds,cb2*ds**2))
    return vals
def calc(h):
    k.prepare(h)
    t=k.response(0)
    q=k.response(2)
    assert q[2]<0
    r=-q[1]/q[2]
    z=-2*(t[0]+2*r*t[1]+r*r*t[2])
    assert t[3]>0 and z>0
    aq=k.response(2,S([0,1]))
    zw=-2*(aq[3]/aq[2])[1]
    print('angular slow normalization Zw', zw.str(12))
    assert zw>0 and abs(zw-z)<R('.01')
    m=action(S([r,1]))
    A2,A3,P4,Q4=[a[0] for a in m]
    assert (A2-q[3]/q[2]).contains(0) and m[0][1].contains(0)
    P4-=m[1][1]**2/(4*q[2])
    print('A2,r,Z,A3,A3c,P4,Q4,(P4+8Q4)c',*[u.str(10) for u in (A2,r,z,A3,A3/(z*z.sqrt()),P4,Q4,(P4+8*Q4)/z**2)])
    for v in vectors(z):
        print('vector J,W,c^2,dt,ds,dss',*[u.str(8) for u in v])
    return A2,z,A3,P4+8*Q4
def boundary(a,b):
    lo=R(a)
    hi=R(b)
    k.prepare(lo)
    assert k.response(2)[3]>0
    k.prepare(hi)
    assert k.response(2)[3]<0
    for _ in range(27):
        mid=(lo+hi)/2
        k.prepare(mid)
        v=k.response(2)[3]
        if v>0:lo=mid
        elif v<0:hi=mid
        else:raise ArithmeticError
    print('angular sign bracket',lo.union(hi).str(15))
    vals=calc(lo.union(hi))
    assert vals[0].contains(0) and not vals[2].contains(0) and not vals[3].contains(0)
    return lo
if __name__=='__main__':
    for eps in [R(0),R(1)/1000]:
        k.eps=eps
        k.Tc=1000/k.integ(R(1))
        print('profile core coefficient',eps)
        h=boundary('.61462882','.61462887') if eps==0 else boundary('.61','.62')
        print('angular crossing minus 0.0001')
        vals=calc(h-R('.0001'))
        assert vals[0]<0
        print('h=.70')
        vals=calc(R('.70'))
        assert vals[0]>0
