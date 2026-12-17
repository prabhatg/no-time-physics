import sympy as s
from flint import arb as A,ctx
import z3 as z
a,x,y,b,c,d,v,t,u,k=z.Reals("a x y b c d v t u k")
def check(name,res,*conds):
    g=z.Solver()
    g.add(*conds)
    assert g.check()==res
    print(name,res)
    if res==z.sat:
        print(*[str(g.model().eval(expr)) for expr in (a,c,d,k,x,y,b)])
check('fixedEll',z.unsat,x>0,x==2*x)
check('shiftedEll',z.sat,x==1,y==2*x,b==10-y,b>0)
check('stellar',z.unsat,x>=1.5,y>0,y<=1.512,2*x*x==y*y)
check('weakStellar',z.sat,x>=1,y==1.51152,2*x*x==y*y)
check('misaligned',z.unsat,2*x==y,y>2,x<=1)
check('budget',z.unsat,c>=-x,c+d<=y,d>x+y)
check('twoHarmonics',z.unsat,u+4*v==1,v>=0,u+16*v==a,a<1)
check('explicitQuartic',z.sat,a==.35129,24*c==4-a,c>=0)
check('explicitSixth',z.unsat,24*c==4-a,a<=1,16-480*c==k,k>=-2)
check('extended',z.sat,a==1,k==1,24*c==4-a,16-480*c+720*d==k,d>0)
theta,r,C,D=s.symbols('theta r C D')
local=s.sin(theta)**2/2+C*s.sin(theta)**4+D*s.sin(theta)**6
chiral=(1-s.sqrt(1-4*r*s.sin(theta/2)**2))/r
for name,P in [('local',local),('chiral',chiral)]:
    obs=[s.factor(P.diff(theta,j).subs(theta,0)) for j in [2,4,6]]
    print(name,*obs)
    assert list(map(s.expand,obs))==([1,24*C-4,16-480*C+720*D] if name=='local' else [1,3*r-1,1-15*r+45*r**2])
for ctx.prec in (160,256):
    M=A('2.435e18');mp=A('.938272');f=(M*mp).sqrt()
    G=A('1555848.307');a=A('.002030978105')
    V=G**4;L=V*a/M**2
    m=A(32).sqrt()*G**2/f
    chi=A('.0755')**4
    pi=A.pi()
    def show(tag,*values):print(ctx.prec,tag,*[x.str(10) for x in values])
    def cond(Q,mu):
        u=A('.00216');d=A('.00467');h=Q*(1+(Q/mu)**2).sqrt()
        return chi*(1/u+1/d+1/h)/(1+(Q/mu)**2)**(A(1)/9)
    show('f slope mI targetf',f,L,m,f/A(2).sqrt())
    assert f/A(2).sqrt()<A('1.5e9')
    for Qs in [[A(60000),A('.001')*f],[A(60000)]]:
        n=len(Qs)
        ell=L/(n*A('.001'))
        mass=(chi*n).sqrt()/f
        show('copies massInMilliElectronVolts rangeMicron ell',A(n),mass*A('1e12'),A('1.973269804e-10')/mass,ell)
        pivot=L*M*A(6).sqrt()/400
        cold=n*chi*A('1e-10')*M*A(6).sqrt()/(4*f)
        DD=AA=scalar=A(0)
        for Q in Qs:
            eta=ell/(Q/f-ell)
            B=12*Q**4/(64*pi**2)
            p=3-2*f*ell/Q
            J=12*B*(p/f)**4*(m/(4*pi))**4
            show('Q eta shell D_V tadpole_cold',Q,eta,4*(G/(4*pi*f))**2/eta,B/V,J/cold)
            DD+=B
            AA+=J
            scalar+=Q/f-ell
        show('totalShell totalD_V pivotFail coldFail P3tadpoleFail',4*(G/(4*pi*f))**2*scalar/(n*ell),DD/V,3*DD/(2*pivot),3*DD/(2*cold),AA/cold)
        assert 3*DD/2>pivot+cold and AA>cold
        for key in ('.05','.1','.2','.4'):
            mu=A(key)
            S=sum(cond(Q,mu) for Q in Qs)
            l=L/S
            shell=4*(G/(4*pi*f))**2*sum(cond(Q,mu)*(Q/f-l) for Q in Qs)/L
            show('mu chiralSlopeRatio ellMatched shellWeighted',mu,S*ell/L,l,shell)
    u=A('.00216');d=A('.00467')
    zz=u*d/(u+d)**2
    for R in [zz,A(0)]:
        alpha=1-3*R
        k=1-15*R+45*R**2
        c=(4-alpha)/24
        bare=16-480*c
        h=(k-bare)/720
        assert bare<-40 and k>-2 and h>0
        show('alpha sixth pairedMimicQuartic c bareSixth mixedSixth d',alpha,k,(4+alpha)/2,c,bare,(bare+k)/2,h)
    show('chi/f4 relativeToH2 atf',chi/f**4,3*chi*M**2/(V*f**2))
