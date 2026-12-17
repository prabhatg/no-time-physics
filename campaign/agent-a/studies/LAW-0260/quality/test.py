from flint import arb as A,ctx
import z3 as z
import sympy as s

q,p,c,b,d,t,a,x,w=z.Reals("q p c b d t a x w")
def check(name,goal,*conditions):
    solver=z.Solver()
    solver.add(*conditions)
    assert solver.check()==goal
    print(name,goal)

check("charges",z.unsat,p+p-p+q==0,p+q!=0)
check("discrete",z.unsat,p+p-p+q==7*x,p+q!=7*x)
check("single-constant",z.unsat,c>=-p,c+d<=q,d>p+q)
check("two-constants",z.sat,c==0,d>0,c+d+b==0)
check("frame",z.unsat,p==0,c==0,c+p-2*d==0,d>0)
check("mapped",z.sat,p==0,c==0,d>0,c+p+b-2*d==0)
check("cp",z.unsat,a>0,x>0,a*x==-a*x)
check("critical",z.sat,b==0,d>0,t>0,t+b*d==t)
check("shell",z.unsat,t>0,w>t/4,t+4*w<=2*t)
check("negative-bare",z.sat,t>0,w>t/4,x<0,t==x+4*w)
check("unfixed",z.sat,q>0,p>0,x>0,t>0,q==p*t,x==2*t,p*x==2*q)
check("rotation",z.unsat,p*p+q*q==1,a>0,x>0,a*x*(p*p+q*q)!=a*x)
u=s.Symbol('u',positive=True)
h=u-1-(u-1)**2/2+(u-1)**3/3-s.log(u)
assert s.simplify(h.diff(u)*u-(u-1)**3)==0
assert [s.diff(u*u*h,u,j).subs(u,1) for j in range(5)]==[0,0,0,0,6]
print("symbolic log remainder and fourth derivative verified")
for ctx.prec in (160,256):
    def show(label,*args):
        print(ctx.prec,label,*(x.str(11) for x in args))
    M=A("2.435e18");f=(M*A(".938272")).sqrt()
    G=A("1552498.7",".1")
    a=A(".002022243",".000000001")
    b=A(".0175543")
    V=G**4
    L=V*a/M**2
    m2=b*V/M**2
    q=b*f**2/(4*M**2)
    chi=A(".0755")**4
    beta=1/A(6).sqrt()
    eps=beta*f/M
    theta=A("1e-10")
    pi=A.pi()
    ell=L/(2*A(".001"))
    limitCold=2*chi*theta/(4*eps)
    limitPivot=L*M/(400*beta)
    show("q eps ell m2 L",q,eps,ell,m2,L)
    show("Jordan residual GeV4 pivot cold",limitPivot,limitCold)
    w=(G/(4*pi))**2
    dm2=16*(2*(1-q)-q**2)*V*w/f**4
    scalarCap=A(".01")*m2*16*pi**2/A("1000")**2
    show("quartic shell |dm2|/m2, scalarPortalCap(1TeV)",dm2/m2,scalarCap)
    wd=m2/(16*pi**2)
    show("formal unit-log |dm2|/m2",16*(2*(1-q)-q**2)*V*wd/(f**4*m2))
    for y in [A(".001"),A("6000")/f-ell]:
        eta=ell/y
        p=1+2/(1+eta)
        m=f*(y+ell)
        D=24*m**4/(64*pi**2)
        d=D/V
        fourth=4*p**4*d/((6-5*q)**2+2*(4-2*q)*(4-4*q))
        show("m y eta p",m,y,eta,p)
        show("D D/V quarticShift",D,d,fourth)
        show("cancellationRatio pivot cold fixedEinsteinCold",3*D/(2*limitPivot),3*D/(2*limitCold),D/(2*limitCold))
        show("etaShellRatio etaLogRatio shellCapGeV",4*w/(f*f*eta),4*wd/(f*f*eta),2*pi*f*(A(".01")*eta).sqrt())
        show("innerRatio torque/axisBound",48*d*eta**3/q,4*eps*d)
        assert d<A(".035") and 48*d*eta**3<q
        assert eta<A(".000001") and 3*D/2>limitPivot+limitCold
        assert 4*w/(f*f*eta)>A(".01")
    show("rotation relative row lag",4*pi*w/f**2)
j=h-(u-1)**4/4+(u-1)**5/5
assert s.simplify(j.diff(u)*u-(u-1)**5)==0
assert [s.diff(u*u*j,u,k).subs(u,1) for k in range(7)]==[0,0,0,0,0,0,120]
print("extended matching verified")
mI=A("9020.35")
var=-mI**2/(16*pi**2)
for y in [A(".001"),A("6000")/f-ell]:
    eta=ell/y
    p=1+2/(1+eta)
    m=f*(y+ell)
    D=24*m**4/(64*pi**2)
    amp=4*D*(p/f)**4
    value=3*amp*var**2
    show("mass fourthCoefficient radialDoubleTadpoleGeV4 qualityRatio",m,amp,value,value/limitCold)
    assert value>limitCold if y>A(".0001") else value<limitCold
# Exploratory response to review #557. Common old G and ell, separate threshold rows.
for m0 in (6000,15000,30000,60000,90000,120000,150000):
    m=A(m0)
    shell=4*w/f**2*(m/(f*ell)-1)
    D=24*m**4/(64*pi**2)
    p=3-2*ell*f/m
    dbl=12*D*(p/f)**4*var**2
    show('thresholdGeV shellRatio D/V radialQuality',m,shell,D/V,dbl/limitCold)
show('unit-shell mass and unit radial quality mass GeV',
     f*ell*(1+f**2/(4*w)), ((limitCold*64*pi**2/(24*12*var**2)).sqrt().sqrt()*f+2*ell*f)/3)
