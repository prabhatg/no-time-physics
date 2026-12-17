"""First-order local contractions, conditional interval contrasts and rational controls."""
from flint import arb as A,ctx
import z3 as z
import sympy as sp

def check(name,goal,*constraints):
    solver=z.Solver()
    solver.add(*constraints)
    assert solver.check()==goal
    print(name,goal)

b,c,e,x,y,w,t,r,m,g,h=z.Reals('b c e x y w t r m g h')
check('cold-insensitive',z.sat,b==0,m==0,x==0,c>0,b+c*x==0)
check('sign-error',z.sat,x>0,c>0,y>0,c>y,b==0,b+x*(c-y)>0)
check('global-erasure',z.unsat,r>0,t>=r+m,m>0,t*t-r*r<=2*r*m)
check('gain-null',z.unsat,r>0,t>r,t*t-r*r<=0)
check('split',z.unsat,w>0,x==56*w,x*x/16-7*w*x>=0)
check('one-row',z.sat,c==2*y,x>0,y>0,x*(c-y)==x*y)
check('two-rows',z.unsat,g!=h,c-g==g,c-h==h)
check('three-rows',z.unsat,b+c==2,b+2*c==1,b+4*c==0)
check('extra',z.sat,b+c+e==2,b+2*c+4*e==1,b+4*c+16*e==0)
check('four-rows',z.unsat,b+c+e==2,b+2*c+4*e==1,b+4*c+16*e==0,b+8*c+64*e==0)
X,U,p=sp.symbols('X U p',real=True)
K=1-sp.re(((X+sp.I*U)**7+(X+sp.I*U)**8)/2).expand()
assert sp.expand(K.diff(X,2)+K.diff(U,2))==0
H=sp.expand(K.diff(X)**2+K.diff(U)**2)
assert sp.expand(H-(X*X+U*U)**6*(49+64*(X*X+U*U)+112*X)/4)==0
for i,pair in enumerate([(0,sp.Rational(113,2)),(-sp.Rational(15,2),sp.Rational(855,2)),(-49,2821)]):
    Kr=sp.diff(K.subs({X:p*sp.cos(U),U:p*sp.sin(U)},simultaneous=True),p,i).subs(p,1)
    assert pair==(Kr.subs(U,0),Kr.diff(U,2).subs(U,0))
print('symbolic Cartesian Hessian and radial jets verified')
def show(name,*args):
    print(name,*(q.str(10) for q in args))
for ctx.prec in (160,256):
    print('bits',ctx.prec)
    chi=A('.0755')**4
    d=A('.005')
    k=A('56.5')
    eps=(A('.938272')/(6*A('2.435e18'))).sqrt()
    v=A('1180484.28888')
    show('all-T universal c',eps*d*k/2)
    # Boxes around printed central values in LAW-0258 hybrid.log only
    xs=[A('9.506345625e-9','2e-18'),A('1.198015241e-5','2e-14'),
        A('0.004974809236','2e-12'),A('0.0001372081861','2e-13')]
    zs=[]
    qs=[]
    for T,x in zip(('.155','1','6','2'),xs):
        a=1/(1+(A(T)/A('.155'))**8)
        R=((a+1)**2+x**2).sqrt()
        zs.append(x*x/R)
        q=x*d*k*a/R
        qs.append(q)
        show(T+' Y/chi, crit c, curvature GeV4, abs mass GeV',x,eps*q/x,chi*q,(chi*q).sqrt()/v)
        if T!='6':
            continue
        for label,w in [('soft',(A('.05')/(4*A.pi()*v))**2),('G',(A(1500)/(4*A.pi()*v))**2),
                       ('formal-heavy',-(A('10.78')/(4*A.pi()*v))**2)]:
            iso=label!='formal-heavy'
            cold=w*d**2/2*(-28 if iso else A('-7796.75'))
            show(label+' w,cold curvature GeV4,abs cold/6 signal',w,cold*chi,abs(cold)/q)
            if iso:
                show('cold leading |phi|, |eta|',(56*w).sqrt()/k,14*d*w/k)
            for s in (-1,1):
                sn=-x/R
                cs=(a+1)/R
                eta2=s*d*k*(1-a*(a+1)/R**2)
                if iso:
                    jet=d**2*(-28*cs-A('56.25')*sn*eta2)
                else:
                    jet=d**2*(A('-6412.5')*cs-A('56.25')*sn*eta2)+s*d*(2821*sn-49*cs*eta2)
                delta=a*w*jet/2
                assert abs(delta)<A('1e-7')*q
                show('s='+str(s)+' hot correction/signal',delta/q)
    # On rows 0,1,2,3 remove the straight line through 0,1.
    def residue(u,j):
        return u[j]-u[0]-(u[1]-u[0])*(xs[j]-xs[0])/(xs[1]-xs[0])
    def weights(j):
        a=(xs[j]-xs[0])/(xs[1]-xs[0])
        return [a-1,-a,A(j==2),A(j==3)]
    def norm(w):
        return sum(abs(t) for t in w)
    def resolution(w,contrast):
        show('weights',*w)
        margin=chi*abs(contrast)/norm(w)
        assert margin>A('1e-17')
        show('contrast GeV4,max abs per-row error GeV4,GeV2',chi*contrast,margin,margin/v**2)
    assert residue(qs,2)>0
    resolution(weights(2),residue(qs,2))
    assert residue(zs,2)>0
    # Positive-sign model fits the negative one by B+c0*x-c1*z=2*q
    c1=-2*residue(qs,2)/residue(zs,2)
    c0=(2*(qs[1]-qs[0])+c1*(zs[1]-zs[0]))/(xs[1]-xs[0])
    B=2*qs[0]-c0*xs[0]+c1*zs[0]
    assert B>0
    show('three match C[GeV4], c, e, cold mass GeV',chi*B,eps*c0,eps*c1,(chi*B).sqrt()/v)
    for j in range(4):
        err=chi*(B+c0*xs[j]-c1*zs[j]-2*qs[j])
        assert err.contains(0) if j<3 else abs(err)>A('1e-15')
        show('fit residual GeV4',err)
    Rz=residue(zs,3)/residue(zs,2)
    resolution([a-Rz*b for a,b in zip(weights(3),weights(2))],residue(qs,3)-Rz*residue(qs,2))
# Additional thermal test. m>0 is curvature magnitude and b the common shift.
check('opposite',z.unsat,m>0,b<m,b> -m,z.Or(b-m>=0,b+m<=0))
check('both-positive',z.unsat,m>0,b>m,z.Or(b-m<=0,b+m<=0))
check('both-negative',z.unsat,m>0,b< -m,z.Or(b-m>=0,b+m>=0))
check('zero-mode',z.sat,m>0,b==m,b-m==0)
check('boundary',z.unsat,m>0,b==-m,b+m!=0)
check('inversion',z.unsat,m>0,b-m>0,b+m<0)
f2=A('2.435e18')*A('.938272')
for s in (-1,1):
    x=A('.0105','.0095')
    # a/chi in (0, 1e-11] in the window
    a=A('5e-12','5e-12')
    R=((1+a)**2+x**2).sqrt()
    sn=-x/R
    cs=(1+a)/R
    eta=s*d*k*(1-a*(1+a)/R**2)
    angular=d**2*2*k**2*cs+s*d*(-A('3248.5')*sn+k*cs*eta)
    radial=d**2*(A('-6412.5')*cs-A('56.25')*sn*eta)+s*d*(A('-1026.5')*sn+A('18.5')*cs*eta)
    bound=A(64)/24*((abs(angular)+abs(radial))*R/(x*d*k*v**2)+1/f2)
    show('thermal abs relative s='+str(s),bound.upper())
    assert bound<A('1e-7')

from scipy.optimize import brentq
from scipy.integrate import quad
from math import pi,atan,sin,cos,sqrt,expm1
T=6.
alpha=6/pi**2*quad(lambda u:u*u/(sqrt(u*u+(10.78/T)**2)*expm1(sqrt(u*u+(10.78/T)**2))),0,100)[0]
print('thermal radial factor %.10f'%alpha)
a=.0755**4/(1+(6/.155)**8)
target=atan(.004974809236)/.005
gap=lambda p:1-(cos(7*p)+cos(8*p))/2-target
candidates=[]
for j in range(1000):
    l,h=pi*j/1000,pi*(j+1)/1000
    if gap(l)*gap(h)>=0: continue
    p=brentq(gap,l,h)
    kr=-(7*cos(7*p)+8*cos(8*p))/2
    kp=(7*sin(7*p)+8*sin(8*p))/2
    cost=a*.005**2*T*T/(24*1180484.28888**2)*(kp**2+alpha*kr**2)
    candidates.append((cost,p))
    print('phi and thermal GeV4 %.11f %.10e'%(p,cost))
assert len(candidates)==7
assert sorted(candidates)[1][0]>1.1*min(candidates)[0]
