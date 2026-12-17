"""Adversarial regular-center tests. No astronomical data."""
import sympy as s
from fractions import Fraction as F
from z3 import Reals, SolverFor, sat, unsat

a,b,da,db,ddb,j,dj,A,B,C,U,V,W=s.symbols("a b da db ddb j dj A B C U V W",nonzero=True)
# g and gS^2 around regular common center in leaf rest coordinates
Q=A+2*U/a+(-1+(a+b)**2/b**2)*j**2/a**2
H=(db/b+(a+b)*j/b**2)/a
dH=sum(s.diff(H,x)*dx for x,dx in zip((a,b,db,j),(da,db,ddb,dj)))
D=-3*(dH/a+H**2-Q/b**2)
Rg=6*(C-2*B-A)
R3=6*(2*b*W+b**2*C-j**2-2*(2*b*V+b**2*B))/b**4
Rf=R3+12*H**2+6*(dH/a-Q/b**2)
Err=Rg-b**2*Rf+2*b*(a-b)*D
moving=s.factor(Err.subs({db:-j,ddb:-dj}))
br=dj+2*W-4*V-2*U+A*(b-a)
assert s.factor(moving+6*br/b)==0
assert s.factor(Err.subs({db:0,j:0,ddb:0,dj:0})+6*br.subs(dj,0)/b)==0
print('static and moving residual after temporal Bianchi',moving)
print('drop temporal derivative of Bianchi, residual',s.factor(Err.subs({db:-j, W:2*V+U-(dj+A*(b-a))/2})))
assert s.factor(Err.subs({db:-j, W:2*V+U-(dj+A*(b-a))/2}))!=0

def test(label,*claims,expected=unsat):
    sol=SolverFor("QF_NRA")
    sol.add(*claims)
    r=sol.check()
    print(label,r)
    assert r==expected
flux,area,lapse,gain,R,G,T,P,x,y,z=Reals('flux area lapse gain R G T P x y z')
test('steady radial flux with zero central luminosity',area>0,lapse>0,area*lapse*flux==0,flux!=0)
test('steady radial flux with central injection',area>0,lapse>0,area*lapse*flux==1,flux!=0,expected=sat)
test('off diagonal root entry in zero flux static frame',gain>0,G==0,T==0,G-gain*R==T,R!=0)
test('nonzero relative shift jet under temporal constraint',x+y==0,x!=0,expected=sat)

# Exact static jets. a_i,b_i are hub-to-leaf proper ratios, u_i=1/b_i.
p=F('.0086543123993')
c=p/(1-2*p)
def jet(u,v):
    n=F(1)
    X=c*(u**3+v**3-2)
    h=(3*v**2+v*(X+6*c-3*c*n*u*u))/(2*X-9*v+12*v*v+3*c*v**3)
    D=(X+6*c-3*c*(n*u*u+h*v*v))/2
    R=2*(X-D)
    T=2*X/u**2-2*D/(u*n)-3*(1/n+3/u-4)
    assert X>0 and D>0 and T>0 and n>0 and h>0
    assert R==c*(u**3+v**3+3*n*u*u+3*h*v*v-8)
    for y,t,matter in [(u,n,T),(v,h,F(0))]:
        # nonrelativistic L source with P/rho = 10^-6, vacuum on R
        rho=matter/(1-F(3,10**6))
        a,b=1/t,1/y
        Rg=matter+3*(a+3*b-4)
        Dg=rho+3*(b-1)-Rg/2
        assert Rg==b*b*R-2*b*(a-b)*D
        A=Dg/3
        C=A+Rg/6
        U=a*(b*b*D/3-A)/2
        W=U-A*(b-a)/2
        # B=V=0, make f identical in shared hub areal radius and time.
        assert A+2*U/a==b*b*D/3
        assert C+2*W/b==b*b*(R/6+D/3)
        assert 2*W-2*U+A*(b-a)==0
        # hydrostatic pressure to the next order in leaf radius
        P=rho/10**6
        P2=-A*(rho+P)/2
        assert 2*P2+A*(rho+P)==0
    ratio=3*(1/n+3/u-4)/T
    w=n/u
    K=u*u/w*(3+2*D/u)+3*c*u**4
    G=u*u*w*(3-(4*X-2*D/w)/(3*u))+c*u**4*(4*w-1)
    return [T,ratio,1/h,K,G]
print('static center family: u, T, fractional trace excess, a_R, K_LL, G_LL')
for k in [4,6,9,15,24]:
    u=F(1,10**k)
    out=jet(u,F(4,3))
    assert out[-1]<0 and out[-2]>0
    print(f'1e-{k}',*[f'{float(o):.8g}' for o in out])

# Algebra for the conditional short-wave symbol.
a,u,v,T,X,c=s.symbols('a u v T X c',positive=True)
D=(2*X/u**2-T-3*(a+3/u-4))*u/(2*a)
w=1/(a*u)
K=u*u/w*(3+2*D/u)+3*c*u**4
G=u*u*w*(3-(4*X-2*D/w)/(3*u))+c*u**4*(4*w-1)
G0=G-c*u**4*(4*w-1)
assert s.factor(3*a*G0+2*X+u**2*(T-12)+3*a*u**2)==0
assert s.factor(K/u+3*a*G+2*u**2*(T-12)+9*u+3*a*u**2-15*c*u**3+3*c*a*u**4)==0
print('positive K_LL and G_LL require positive',s.factor(K/u+3*a*G))
z1,z2=s.symbols('z1 z2')
assert s.expand(v**4*u**4*((4*z1-1)+(4*z2-1)-2*(2*z1+2*z2-1)))==0
print('rank contribution cancels on (v²,-u²)')
# U=c u, V=c v, t=T-12. Exact implications, scaled to avoid divisions.
t,U,V,c,a=Reals('t U V c a')
test('diagonal positivity needs 15cu > 2(T-12)',x>0,y>0,z>0,x+y==15*U-2*t-z,15*U<=2*t)
test('large trace needs cu > 16/5',t>=24,15*U>2*t,5*U<=16)
test('right cubic certificate',(2*V**3-12*V**2+64)!=2*(V-4)**2*(V+2))
test('large cu forces 2X > 12v²',c>0,100*c<1,5*U>16,V>0,2*(U**3+V**3-2*c**3)<=12*V**2)
test('left bare gradient negative',a>0,x>0,t>=24,y>0,3*a*z==-x-y*(t+3*a),z>=0)
test('right bare gradient negative',a>0,x>0,y>0,3*a*z==-x-3*a*y,z>=0)
test('negative on rank null',x<0,y<0,U>0,V>0,V**4*x+U**4*y>=0)
