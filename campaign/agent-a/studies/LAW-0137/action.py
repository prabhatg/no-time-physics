"""Field limit, local stress, counterexample, kinetic determinant, minimal TT vertex."""
import sympy as s
from sympy import Rational as R
x,y,l,S,P,m,q,v,a,A,B,k,z,h,c,b,t,n,u,X,M,d,w=s.symbols(
    'x y l S P m q v a A B k z h c b t n u X M d w',positive=True)
def check(name,left,right):
    assert s.simplify(left-right)==0,(name,left,right)
    print(name,s.factor(right))
# Integrands in 1/(16 pi²) units. A complex spin-one has g=2 and gauge subtraction.
K=s.series(x/s.sinh(x),x,0,5).removeO()
scalar=K*K.subs(x,y)
fermion=-2*scalar*s.cosh(x)*s.cosh(y)
vector=scalar*(2*s.cosh(2*x)+2*s.cosh(2*y)-1)
def degrees(f):
    p=s.series(f.subs({x:t*x,y:t*y}),t,0,5).removeO().expand()
    return p.coeff(t,2).coeff(x,2),p.coeff(t,4)
for name,f,beta,quartic in [('H',fermion+2*scalar,-1,R(1,3)),
        ('W',vector+2*fermion+scalar,2,R(10,3)),
        ('full',vector+4*fermion+5*scalar,0,4)]:
    z2,z4=degrees(f)
    check(name+' Maxwell',z2,beta)
    check(name+' quartic',4*z4,quartic*(x*x-y*y)**2)
check('beta zero',8*(-1)+4*2,0)
check('anomaly',8*(5*2+8)/s.Integer(24),6)
check('image trace',R(1,2)*(R(10,3)+2*R(1,3)),2)
check('crosscap',R(1,2)*(R(10,3)-2*R(1,3)),R(4,3))
check('vacuum hyper hAA',1+2*R(-1,2),0)
# U(1) x U(1) alternative with holomorphic masses in root-of-unity triplets.
root=(-1+s.I*s.sqrt(3))/2
for p in [1,2]:
    check('mass derivative '+str(p),sum(root**(-j*p) for j in range(3)),0)
charges=[(1,sign*c) for sign in [-1,1] for _ in range(9)]+[(0,1)]*3
for power,target in enumerate([6,0,6*c*c,0,6*c**4+1]):
    check('moment '+str(power),sum(i**(4-power)*j**power for i,j in charges)/s.Integer(3),target)
# Stress from a metric variation. F_xy=B, wave along x.
U=S+A*(S*S+P*P)
D=U.diff(S).subs(S,-B**2/2)
for pol,ij in [('plus',1),('cross',2)]:
    F=s.zeros(4)
    F[1,2]=B+(z if ij==1 else 0)
    F[1,3]=z if ij==2 else 0
    F=F-F.T
    G=s.diag(-1,1,1,1)
    if ij==1:G[2,2]+=h;G[3,3]-=h
    else:G[2,3]=G[3,2]=h
    invariant=s.trace((G.inv()*F)**2)/4
    density=s.sqrt(-G.det())*U.subs({S:invariant,P:0})
    vertex=density.diff(h,z).subs({h:0,z:0})
    check(pol,vertex,B*(D-(B*B*A if ij==1 else 0)))
check('y speed',s.series(1-2*A*X/(1-A*X),X,0,2).removeO(),1-2*A*X)
check('z speed',s.series((1-A*X)/(1+A*X),X,0,2).removeO(),1-2*A*X)
# force, slope and radial curvature of field-limit response
check('radial derivative',(6/v**4).diff(v),-24/v**5)
check('radial curvature',(6/v**4).diff(v,2),120/v**6)
K=s.Matrix([[u*k*k+a,s.I*b*k],[-s.I*b*k,v*k*k+c]])
check('coupled inverse propagator',(x*s.eye(2)-K).det(),(x-u*k*k-a)*(x-v*k*k-c)-b*b*k*k)
check('field reversal',K.det(),K.subs(b,-b).det())
# Rank-one stress tensor identity in parallel E and B frame.
check('stress square',4*((x*x+y*y)/2)**2,4*(((x*x-y*y)/2)**2+x*x*y*y))
check('silent on n=1,2',((X-1)*(X-4)).subs(X,9),40)
