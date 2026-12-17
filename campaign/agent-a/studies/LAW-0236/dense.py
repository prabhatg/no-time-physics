import sympy as S
from flint import arb as R
import sys
sys.path.insert(0,"tide")
import pole as p
from tide import direct,dual,adj,schur
import numpy as np
import math
A,B,x,T=S.symbols('A B x T')
H={(i,j):T*(1 if i==0 else -1) for i in range(4) for j in range(1,4)}
l=[0,x,x,x]
assert S.expand(-4*direct(l,0,A,B,H)-6*T*(A+B*x))==0
assert S.expand(-4*direct(l,2,A,B,H)+2*T*B*x)==0
print('dense direct coefficients verified')
# independent curvature expressions at T=10 using the enclosed spherical solution, zero radial derivative at center
u,v=p.U,p.V
h=p.bg(u,v,R(10))
def coreH(g,z):return {(i,j):g if i==0 else -z for i in range(4) for j in range(1,4)}
hh=coreH(h[2],h[3])
for j in (0,2):
    E=[]
    out=[]
    for b,i in ((u,4),(v,5)):
        D=[R(1),b,b,b]
        l=[d-1 for d in D]
        d=[1/r-1 for r in D]
        # exchange = -3 J^2/4 (time), or (J^2-4JW)/4 (space)
        J=1+4*(b-1)**2
        F=-3*J**2 if j==0 else J**2-4*J
        U=-6*h[i+2]*4*(b-1) if j==0 else 2*h[i]*4*(b-1)
        assert (4*direct(l,j,0,4,coreH(h[i],h[i+2]))-U).contains(0)
        out.append(-(F+U)*D[j]**2/b**3-4*(direct(d,j,1,5,hh)+dual(d,j,1,5,hh)))
        E.append(adj(d,j,1,5))
    a,b=E
    ll=out[0]-4*p.c*schur(a,a)
    rr=out[1]-4*p.c*schur(b,b)
    lr=-4*p.c*schur(a,b)
    det=ll*rr-lr**2
    print('center axis, LL RR det',j,ll,rr,det)
    assert rr>0 and (ll<-566 and det<0 if j==0 else ll>75 and det>0)
# calibration and cutoff sensitivity
eps=2.12e-6
rs=6.957e8
hc=1.973269804593025e-7
for mass in [math.sqrt(2*eps/30.4675404)*hc/rs,1.36e-32,3.17e-28]:
    scale=(mass**2*2.435e27)**(1/3)
    radius=(2*eps*rs*(hc/mass)**2/10)**(1/3)
    U=.546351343*radius
    q=1000*hc/U
    rate=.4830079*q/6.582119569e-16
    print('m, Lambda, R10, mR, q, Lambda/q, e-fold(s)',*(f'{v:.9g}' for v in (mass,scale,radius,mass*radius/hc,q,scale/q,1/rate)))
# Time axis, q=0 in the principal symbol. The exchange and direct coefficients are homogeneous.
def temporal():
    E=[]
    out=[]
    for b,z,i,dl in ((p.u,p.u+p.du,4,p.dl[0]),(p.v,p.v+p.dv/p.dl[1],5,p.dl[1])):
        l=[0,z-1,b-1,b-1]
        d=[0,1/z-1,1/b-1,1/b-1]
        E.append(adj(d,0,1,5))
        J=adj(l,0,0,4)
        out.append(-4*((schur(J,J)+direct(l,0,0,4,p.hess(i,dl)))/(b*b*z)
                     +direct(d,0,1,5,p.hub)+dual(d,0,1,5,p.hub)))
    a,b=E
    ll=out[0]-4*p.c*schur(a,a)
    rr=out[1]-4*p.c*schur(b,b)
    lr=-4*p.c*schur(a,b)
    det=ll*rr-lr**2
    print('exterior time LL RR det',ll,rr,det)
    assert rr>0 and det>0
temporal()
