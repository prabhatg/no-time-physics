from fractions import Fraction as R
from math import ceil
import numpy as np
import sympy as sp
def out(*x): print(*(f'{v:.10g}' if isinstance(v,(float,np.floating)) else v for v in x))
def dr(H,D,a,x):
    J=sp.ones(H.rows,1)
    A=sp.eye(H.rows)-a*H
    B=A-x*D
    assert A.is_positive_definite and B.is_positive_definite
    return sum(B.inv()*J)
def pair(h):
    return sp.diag(1,h)
def exact(H,D,a,s):
    J=sp.ones(H.rows,1)
    assert H.is_positive_definite and (H-D).is_positive_definite
    L=sp.eye(H.rows)-a*H
    W=np.diag([float(1/sp.sqrt(k)) for k in L.diagonal()])
    v=W@np.ones(H.rows)
    z,q=np.linalg.eigh(W@np.array(D,float)@W)
    weights=(q.T@v)**2
    f=[dr(H,D,a,k*s) for k in range(3)]
    assert max(abs((weights/(1-z*k*float(s))).sum()-float(y)) for k,y in enumerate(f)) < 1e-12
    first=(f[2]-f[0])/f[0]
    second=(f[2]-2*f[1]+f[0])/f[0]
    assert second>=0
    assert (second==0)==(D*L.inv()*J==sp.zeros(H.rows,1))
    return f,first,second
a0,a1,a2=0,sp.Rational(3,4),sp.Rational(9,10)
def scan(name,H,D):
    out(name,'D',str(D).replace(' ',''))
    d=(H.inv()*D).eigenvals()
    out('squared speeds',*(1-x for x in sorted(d.keys())))
    for a,s in [(a0,sp.Rational(1,10)),(a1,sp.Rational(1,10)),(a2,sp.Rational(1,25))]:
        f,p,c=exact(H,D,a,s)
        out('a step F0 F1 F2 end curvature',a,s,*f,float(p),float(c))
        if name=='deficit':
            if a==0:assert p==0
            if a==a1:assert p>sp.Rational(1,1000)
        if name=='extra':
            if a==a2:out('extra holdout at .001',bool(p>sp.Rational(1,1000)))
            else:assert p==c==0
H=pair(sp.Rational(1,4))
scan('metric',H,sp.zeros(2))
scan('permutation',H,H-H[::-1,::-1])
scan('deficit',H,sp.Matrix([[1,-1],[-1,1]])/10)
H3=sp.diag(1,sp.Rational(1,4),sp.Rational(1,2))
J=sp.ones(3,1)
v=J.cross((sp.eye(3)-a1*H3).inv()*J)
D=v*v.T/(2*(v.T*H3.inv()*v)[0])
scan('extra',H3,D)
# finite bound from the sum of measured first differences
for h in [.25,.99]:
    H=np.array([1.,h])
    U=np.array([1/(1-a*H) for a in [0,.75]]).T
    Q=np.sqrt(H[:,None])*U
    t=np.linalg.svd(Q,compute_uv=False)[-1]**2
    K=U.sum()/(.2*t)
    out('h sigma_sq bound_coefficient eps .001 .0001 precision_for_1pct_squared_speed',h,t,K,K*.001,K*.0001,.01/K)
# Kinematics in the parent's fitted mass units
for a in [0.,.75]:
    for x in [.1,.2]:
        nu=1.31335*np.sqrt(a+x)
        period=2*np.pi*36.3296113/np.sqrt(x)
        out('a x THz um phase_speed_over_c',a,x,nu,period,np.sqrt((a+x)/x))
# two independently averaged settings on each of two columns
for eps in [.001,.0001]:
    sigma=.01
    N=ceil((5*2*sigma/eps)**2)
    out('eps simultaneous_L2_of_two_contrasts_5rms_shots_per_setting',eps,N)
