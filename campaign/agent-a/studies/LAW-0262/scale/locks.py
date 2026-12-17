"""The local scale problem. All energies in GeV unless indicated."""
from flint import arb as A, ctx
import z3 as Z

# Ratios are normalized to the target stiffness K a^2.
x,y,R,U,h,l,t,e,m,b=Z.Reals("x y R U h l t e m b")
def test(name,ans,*args):
    s=Z.SolverFor("QF_NRA")
    s.add(*args)
    assert s.check()==ans
    print(name,ans)
    if ans==Z.sat:
        print('witness',sorted((str(k),str(s.model()[k])) for k in s.model().decls()))
test("nonunique",Z.sat,x>0,y>0,x*x==y*y,x!=1,y==2)
test("match",Z.unsat,x>0,y==1,x*x==y*y,x!=1)
test("rayleigh",Z.unsat,R>=0,R<=Z.RealVal("1e-24"),0<=b,b<=Z.Q(1,9),
     l>=.81,l<=R*(1-b)**2)
test("rigidLimit",Z.unsat,b>Z.Q(1,10),b<=Z.Q(1,9),l>=Z.Q(81,100),l<=(1-b)**2)
test("pin",Z.sat,R==5,b==0,l*(1+R)==R*(1-b)**2,l>.81)
test("det",Z.unsat,(x*x+U*y*y)*(1+U)-(x+U*y)**2!=U*(x-y)**2)
test("staticNoHeavy",Z.unsat,R>=0,R<Z.Q(81,19),b>=0,b<=Z.Q(1,9),l*(1+R)==R*(1-b)**2,l>=.81)
test("eigenNoHeavy",Z.unsat,h>=1+R,R>=0,R<Z.Q(81,19),b>=0,b<=Z.Q(1,9),l*h==R*(1-b)**2,l>=.81)
test("scaleStretch",Z.unsat,0<=t,t<=Z.Q(2,9),(2-t)*e==1,Z.Or(e<.5,e>Z.Q(9,16)))
test("sextic",Z.unsat,m>0,x>0,x**4==m*m,x*x!=m)
test("shared",Z.unsat,x>0,y>0,l>0,h>=l,l*h==x*x*y*y-(x*y)**2)
test("paired",Z.sat,x==1,y==1,x*y+(-x)*y==0,(2*x*x)*(2*y*y)>0)
test("absolute",Z.unsat,x>=51.63,y<=54.04,y>=0,t>=.10,x*x<=y*y*(1-t))
test("positive",Z.sat,x==52.325,y==56.976,t==.12,x*x<=y*y*(1-t))
test("rank2",Z.unsat,x*y!=b*t,(x*x+b*b)*(t*t+y*y)==(x*t+b*y)**2)

def out(k,*vals):print(k,*(v.str(12) for v in vals))
def evaluate(bits):
    ctx.prec=bits
    print('precision',bits)
    M=A('2.435e18')
    P=A('.938272')
    f=(M*P).sqrt()
    G=A('1555848.307')
    g=G**2/P**2
    K=8*g**2*P**2
    a=2*P/f
    m0=K.sqrt()*a
    hc=A('6.62607015e-34')*299792458/(2*A.pi()*A('1.602176634e-19'))*10**6 # eV microns
    out('f g sqrtK a m0 H',f,g,K.sqrt(),a,m0,G**2/(A(3).sqrt()*M))
    out('Kmin90_muGeV freeQuartic loopIndicator',K.sqrt()*9/A(19).sqrt(),24*g**2,3*(24*g**2)/(16*A.pi()**2))
    out('sextic mass falseHeight/nominal etaAbs',2*P,P**2*f**2/(3*G**4),3*M/P)
    out('worst mobile plateau relative to G4',2*P**2/G**4)
    assert 2*P**2/G**4<A('3.1e-25')
    # h≥K+U, h≤tr, det=K U (a-b)^2.
    # b/a=d/2∈[0,1/9], .01≤U≤4. Bound l between det/tr and det/(K+U).
    lower=(A('.1')*a*8/9)/(1+a**2+4/K*(1+(a/9)**2)).sqrt()
    upper=2*a
    # eigenvector (1,z). z=(K*a+U*b)/(K+U-l).
    # z≤a from l≤U*(a-b)^2≤U*(1-b/a), and z≥a K/(K+4)
    zmin=a*K/(K+4)
    alphaMin=2*(M*zmin/P)**2/(1+a*a)
    alphaMax=2*(M*a/P)**2
    out('uniform light eV',lower*10**9,upper*10**9)
    out('uniform range micron',hc/(upper*10**9),hc/(lower*10**9))
    out('uniform strength',alphaMin,alphaMax)
    assert lower*10**9>A('.11') and upper*10**9<A('2.49')
    assert hc/(upper*10**9)>A('.079') and hc/(lower*10**9)<A('1.79')
    assert alphaMin>A('2e19')
    # Explicit heavy threshold interpolation for a cubic carrier.
    Q=A(60000)
    ell=A('2.00713e-12')
    lam=A('.1')
    d=(3-2*ell*f/Q)*A(2)/27*Q**2/(Q**2+lam**2)
    b=d*P/f
    assert A('.2')<d<A(2)/9
    p0=P*((1+(Q/lam)**2).log()/(-27)).exp()
    out('threshold d P0 P0/P rigidRadialGeV',d,p0,p0/P,m0*(1-d/2))
    out('rigid plateau ratio eta', (p0/P)**4,M**2*8*ell**2/(27*lam**2))
    for mu in (A('.1'),A(1),A('2'),K.sqrt(),10*K.sqrt()):
        U=mu**2
        tr=K*(1+a*a)+U*(1+b*b)
        det=K*U*(a-b)**2
        high=(tr+(tr*tr-4*det).sqrt())/2
        low=det/high
        z=(K*a+U*b)/(K+U-low)
        strength=2*(M*z/P)**2/(1+z*z)
        assert high-K-U>0 and low>0 and low<min(U,K)*(a-b)**2
        out('mu lightGeV range_um alpha massFraction radialFraction',mu,low.sqrt(),
            hc/(low.sqrt()*10**9),strength,low.sqrt()/m0,1/(1+z*z))
    # Flux branch, pole overlap and torsion cap. Table 11.4 local rows.
    X=A('.0755')**2
    v=X/(f*m0)
    charge=(A(1)/A(6).sqrt()-d*M/f*v)/(1+v*v).sqrt()
    rel=2*charge**2
    out('shared v alpha gammaPPN fluxQuanta_single fluxQuanta_pair',v,rel,
        (1-rel)/(1+rel),A(2).sqrt()*G**2/(2*A.pi()*X),G**2/(2*A.pi()*X))
    assert rel>A('.33333')
    for column,low,high,lo,hi in [('absolute','.419','.300',50,56),('positive','.350','.251',56,63)]:
        end=lo*((A(hi)/lo).log()*(1/(3*A(low))).log()/(A(high)/A(low)).log()).exp()
        for number in ['75','75.5','76']:
            bare=hc*f/(A(number)**2*1000)
            cap=1-(bare/end)**2
            out(column+' root bareLimit end cap',A(number),bare,end,cap)
            if column=='absolute':assert cap<A('.1')
    # Sensitivity of the implicit hinge to independent inputs.

    # This diagnostic compares logarithmic shifts of common f and the carrier.
    out('implicit log response f to coefficient or UV proton normalization',1/(2-d))
    out('implicit log response f to carrier/Y at fixed other parameters',d/(2-d)/(3-2*ell*f/Q))
for bits in (144,240):evaluate(bits)
