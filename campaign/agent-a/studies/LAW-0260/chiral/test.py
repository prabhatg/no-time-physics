from flint import arb as A,ctx
from math import sqrt,cos,acos,sin
from scipy.optimize import brentq
import z3 as z
u,d,h,p,q,t,a,b,c,s,w,k,x,y=z.Reals('u d h p q t a b c s w k x y')
def ask(tag,res,*eqs):
    j=z.Solver()
    j.add(*eqs)
    assert j.check()==res
    print(tag,res)
    if res==z.sat: print(j.model())
ask('positive',z.unsat,u>0,d>u,h>0,h*(u+d)<u*d,u*d-h*(u+d)<=0)
ask('Dashen',z.sat,u==2,d==5,h==2,h*(u+d)>u*d,h*(d-u)<u*d)
ask('edge',z.unsat,d>u,u>0,h>0,h*(d-u)>=u*d,h*(u+d)<=u*d)
ask('mixed',z.unsat,a>0,b>0,c>=0,c<1,a*a+b*b+2*a*b*c>=(a+b)**2)
ask('parity',z.sat,a>0,b>0,c>0,b*(a+c)-a*c==0)
ask('aligned',z.unsat,a>0,b>0,c>0,(a+b)*x+b*c==0,x>=0)
ask('samePole',z.sat,x==0,y==1,u==1,d==3,a==x*u+(1-x)*d,b==y*u+(1-y)*d,a!=b)
ask('shape',z.unsat,p>0,q>0,p+q==1,p**3+q**3>=1)
for ctx.prec in (160,256):
    U=A('.00216');D=A('.00467');y=A('.001');f=A('1511519871');G=A('1552498.707')
    chi=A('.0755')**4;target=A('1.981346346e-15')
    eta=A('9.906731731e-10');M=A('2.435e18');B=A('.01755426009')*G**4/M**2
    P=U*D/(U+D);Q=U*D/(D-U)
    def show(tag,*vs):
        print(ctx.prec,tag,*(v.str(10) for v in vs))
    show('hLow_hHigh_mPole',P,Q,(2*chi).sqrt()/f)
    for key in ('.05','.1','.2','.4'):
        mu=A(key)
        def match(e):
            m=y*f*(1+e)
            h=m*(1+(m/mu)**2).sqrt()
            S=chi*(1/P+1/h)
            return S/(1+(m/mu)**2)**(A(1)/9),h,S
        S,h,Sf=match(eta)
        ratio=2*S*y*eta/target
        assert abs(ratio-1)>A('.01')
        # Enclose root of fit over positive eta, holding cold chi fixed.
        est=eta/ratio
        L=est*A('.99999999');R=est*A('1.00000001')
        assert 2*match(L)[0]*y*L<target<2*match(R)[0]*y*R
        J=A('1.6e-9','1.5e-9')
        assert J.contains(L) and J.contains(R)
        show('mu_S0_ratio_newEta',mu,S,ratio,est)
        # Direct Cartesian pivot Hessian per sector. Use 2 identical sectors.
        T,H,F=match(J)
        cart=2*T*(y*J)**2
        xx=cart*(2/mu-2*(U+D+4*T**(A(1)/3)/3)/(9*mu**2))
        yy=xx-cart/P
        show('HessianOverTilt_coldFractionalScreen',xx/B,yy/B,P/H)
        assert abs(yy/B)<A('1e-8') and abs(xx/B)<A('1e-8')
        shape=((1/U)**3+(1/D)**3+(1/h)**3)/(1/U+1/D+1/h)**3
        show('minusQuarticOverChi',shape)
        assert shape>A('.35') and shape<A('.36')
        # Vacuum energy change after subtraction, rationalize large terms
        m=y*f*(1+eta)
        E0=-S**(A(4)/3)-S*(U+D)
        Ef=-Sf**(A(4)/3)-Sf*(U+D+mu*m/((m*m+mu*mu).sqrt()+m))
        show('E0minusEf_traceTorqueOverTarget',E0-Ef,8*(E0-Ef)/(M*A(6).sqrt()*target))
    show('CPboundEqual_CPboundTenToOne',A('2e-10'),A('1.1e-10'))
# Numerical cross-check. Solve signed stationarity on the negative axis.
u=.00216;d=.00467;mu=.1;y=.001;f=1511519871.;G=1552498.707
chi=.0755**4
p=u*d/(u+d);q=u*d/(d-u)
def h(m):return m*sqrt(1+(m/mu)**2)
def match(e):
    m=y*f*(1+e)
    return chi*(1/p+1/h(m))/(1+(m/mu)**2)**(1/9)
e=brentq(lambda a:2*y*a*match(a)-1.981346346e-15,0,1e-8,xtol=1e-24)
def mass(r):return y*r*(e+(r/f)**2)
print('central matched eta %.12g'%e)
for H in [p/2,p,(p+q)/2,q,2*q]:
    m=brentq(lambda a:h(a)-H,0,.1)
    r=brentq(lambda a:mass(a)-m,0,f)
    C=max(-1,min(1,((u*d/H)**2-u*u-d*d)/(2*u*d)))
    ang=acos(C)
    rate=y*(e+3*(r/f)**2)*2*G**2*(r/f)**2*sqrt(1-(r/f)**4/2)/m
    k=match(e)*(1+(m/mu)**2)**(1/9)/(1/p+1/H)
    print('h m r alphaSum rate chi',*['%.10g'%w for w in [H,m,r,ang,rate,k]])
