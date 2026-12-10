"""Exploratory preferred-medium check. Exact arithmetic in 2+1 dimensions."""
from fractions import Fraction as F

s = F(3,4)
delta = 1-s*s
a, b = F(25,24), F(7,24)
zero, one = F(0), F(1)
axes = {'x':(one,zero), 'y':(zero,one), 'oblique':(F(3,5),F(4,5))}

def dot(u,v):
    return u[1]*v[1]+u[2]*v[2]

def g(u,v):
    return u[0]*v[0]-dot(u,v)

def h(u,v):
    return g(u,v)-delta*u[0]*v[0]

def Q(u,v):
    # Two calculations of C^2, by vectors and by preferred-frame velocities.
    r = h(u,v)**2/(h(u,u)*h(v,v))
    uv = dot(u,v)/(s*s*u[0]*v[0])
    uu = dot(u,u)/(s*u[0])**2
    vv = dot(v,v)/(s*v[0])**2
    assert uu<1 and vv<1 and r==(1-uv)**2/((1-uu)*(1-vv)) and r>=1
    return r

def sign_R(p,m,r):
    # sign of (sqrt(p)+sqrt(m))/2 - sqrt(r). Retain the sign before squaring.
    d = 4*r-p-m
    if d<0:
        return '+'
    return '+' if 4*p*m>d*d else '-' if 4*p*m<d*d else '0'

def check(gamma,j,axis):
    assert gamma**2-j**2==1
    def boost(t,x,y):
        return gamma*t+j*x, j*t+gamma*x, y
    U = boost(one,zero,zero)
    x,y = axes[axis]
    N = boost(zero,x,y)
    P = boost(a,b*x,b*y)
    M = boost(a,-b*x,-b*y)
    B = boost(F(41,40),-F(27,200),F(36,200))
    for V in [U,P,M,B]:
        assert g(V,V)==1 and h(V,V)>0 and V[0]>0
    assert g(N,N)==-1 and g(N,U)==0
    assert g(U,P)==g(U,M)==a and g(U,B)==F(41,40)
    assert g(P,B)+g(M,B)==2*a*g(U,B)
    qp, qm = Q(U,P), Q(U,M)
    d, n = h(U,U), N[0]
    assert qp-qm==4*a*b**3*delta*gamma*n*(d+delta*n*n)/(d*h(P,P)*h(M,M))
    assert (qp==qm)==(n==0)
    sign = sign_R(Q(P,B),Q(M,B),qp*Q(U,B))
    if not n:
        assert sign=='0' and qp==1+b*b/(1-a*a*delta*gamma*gamma)
    return qp,qm,sign

print('centre_v axis Q_plus Q_minus sign_R')
for gamma,j in [(one,zero),(F(13,12),F(5,12))]:
    for axis in axes:
        print(j/gamma,axis,*check(gamma,j,axis))
assert check(one,zero,'y')[0]<check(F(13,12),F(5,12),'y')[0]
