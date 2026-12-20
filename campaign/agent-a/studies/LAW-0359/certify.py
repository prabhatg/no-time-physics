"""Independent Arb verification. The only input to this script is a decimal witness."""
from flint import arb as R,arb_mat as M,ctx
ctx.prec=256
a,b=R(3)/5,R(15)/17
def tr(x):return x.transpose()
def dot(x,y):return (tr(x)*y)[0,0]
def pd(x):
    for k in range(1,7):
        assert M([[x[i,j] for j in range(k)] for i in range(k)]).det()>0
def e(i):return M([[int(j==i)] for j in range(6)])
v=(-R(1)).exp()*(R(781)/840-R.pi()/30)/45
k=R(1)/4
t=(1+v)*(1+k*k)-2*k+1
d=(t*t-4*v).sqrt()
l=(1-(1+k*k)*(t-d)/2)/d;h=1+k*k-l
T=M([[int(i==j) if j else [1,l,(l*h).sqrt(),h,1,1][i] for j in range(6)] for i in range(6)])
f=[1,-2,3,-4,5,-6]
V=T*M([[R(int(i==j%6))-(2*R(f[i])*f[j%6]/91 if j>=6 else 0) for j in range(12)] for i in range(6)])*(1/R(2).sqrt())
ys=[R(i*i-4)/(i*i+4) for i in [4,5,6,7,8,5,8,7,6,5,4,7]]
def moment(g):
    return M([[sum(V[i,p]*V[j,p]*g(y) for p,y in enumerate(ys)) for j in range(6)] for i in range(6)])
def g(y):return (1-y*y).sqrt()/4
slope=(g(b)-g(a))/(b-a)
def chord(y):return g(a)+slope*(y-a)
delta=moment(lambda y:g(y)-chord(y))[0,0]
B=moment(lambda y:1);A=moment(lambda y:y)
N=B*b-A;K=N.inv()*(2*b)
U=(B+(B*(a+b)-A)*(1/(a*b)))*R('.5')
W=U-(B+B*A.inv()*B)*R('.5')
pd(N);pd(W)
assert U[0,1]>(W[0,0]*W[1,1]).sqrt() and U[0,2]>(W[0,0]*W[2,2]).sqrt()
ml,mh=R('.0656413936337'),R('1.25114250128')
tau=((4-(mh+ml)**2)*(4-(mh-ml)**2)).sqrt()/2/(1-ml**2).sqrt()
def branch(r):return tau*r*r/(1+tau*r*r)
def rho(t):
    y=1/(1/a-t)
    return 2*a*b*(R(1)/16+slope*slope)*y/(g(y)+chord(y))
def dr(t):
    y=1/(1/a-t)
    return rho(t)*y*(1-y*(slope-y/(16*g(y)))/(g(y)+chord(y)))
def cost(q):return q[0,0]**2*rho(dot(q,K*q))
def joint(q):return (U[0,2]-q[0,0]*q[2,0])/(U[0,1]-q[0,0]*q[1,0])
for line in open('dual.dat'):
    sign,*vals=line.split()
    sg=int(sign)
    lam,mu,r=map(R,vals[6:])
    q=M([[R(x)] for x in vals[:6]])
    assert lam>0 and mu>0
    # A tiny pull toward the axis leaves room to tune the exact visibility.
    eps=R('1e-8')
    q1=q*(1-eps)+(W*e(0))*(eps*q[0,0]/W[0,0])
    assert cost(q1)<delta
    low,high=R(1),1+eps*5
    assert cost(q1*high)>delta
    for i in range(35):
        mid=(low+high)/2
        if cost(q1*mid)<delta:low=mid
        else:high=mid
    qa=q1*low.union(high)
    assert dot(qa,W.inv()*qa)<1
    assert 0<dot(qa,K*qa)<1/a-1/b
    inner=branch(joint(qa))
    # Global tangent at q, use a slightly relaxed slope and dual eigenvalue
    t=dot(q,K*q)
    assert 0<t<1/a-1/b
    u=e(0);j=K*q*q[0,0]
    d=(rho(t)-rho(0))/t
    G=(u*tr(u))*rho(0)+(u*tr(j)+j*tr(u))*d+(j*tr(j))*((dr(t)-d)/t)
    r+=sg*R('1e-8')
    w=(e(1)*r-e(2))*sg
    J=(u*tr(w)+w*tr(u))*R('.5')
    mu+=R('2e-9')
    pd(W.inv()*mu-J+G*lam)
    ub=sg*(U[0,2]-r*U[0,1])+mu+lam*(delta-cost(q)+dot(q,G*q))
    assert ub<0
    outer=branch(r)
    assert 0<sg*(outer-inner)<R('1e-7')
    print('certified',sg,'outer',outer.str(12),'inner',inner.str(12),'negative dual bound',ub.str(5))
