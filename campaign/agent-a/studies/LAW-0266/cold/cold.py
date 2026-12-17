"""Force and slope windows. All internal masses in GeV."""
from flint import arb as A,ctx
from z3 import Solver, Reals, sat, unsat
ctx.prec=192
M=A('2.435e18'); mp=A('.938272'); f=(M*mp).sqrt()
pi=A.pi(); beta=1/A(6).sqrt()
G=A('1555848.307'); H2=G**4/(3*M*M)
# radial curvature from the tree profile (1−q z−(1−q) z²)^2.
q=A('.02020494')*f*f/(4*M*M)
ms=(A(8).sqrt()*(2-q)*G**2/f)
hc=A('6.62607015e-34')*299792458*A('1e-3')/(2*pi*A('1.602176634e-19'))
zeta=A('1.26607058e-5')
# Absolute and positive 95% knots transcribed in LAW-0262.
def allowed(x,j):
    if j==0:
        lo,hi,y,z=50,56,A('.419'),A('.300')
    else:
        lo,hi,y,z=56,63,A('.350'),A('.251')
    assert lo<=x<=hi
    return y*((z/y).log()*(x/lo).log()/(A(hi)/lo).log()).exp()
def out(label,*xs):print(label,*[A(x).str(11) for x in xs])
def run(d,u,w,v,threshold=False):
    C=(3*(d**4+2*u**4+4*w**4)+2*1100**4)/(16*pi*pi)
    # |W'0| <= .052662 H² f²/2 and |W0−W1| <3.02e3.
    E=A('.052662')*H2*f*f/2+6040
    wp=-C+A(0,E)
    c=8*beta*wp/(M*f)
    ma=v**2/f
    T=ms*ma
    r=-c/T
    # exact eigenvalue via product and heavy root
    root=((ms**2-ma**2)**2+4*c**2).sqrt()
    high=(ms**2+ma**2+root)/2
    low=T**2*(1-r**2)/high
    out('D U Q u C c mix ratio light pole squared',d,u,w,v,C,c,r,low)
    if low<0:
        out('required radial mass, diagonal phase mass in meV',-c/ma,-c/ms*A('1e12'))
        assert r>7
        return
    assert low>0
    t=-c/(ms**2-low); cos=1/(1+t*t).sqrt()
    F=hc/low.sqrt()
    out('mass meV, lambda microns, mixing t, shift of relative coupling at unit radial charge',low.sqrt()*A('1e12'),F,t,t*M/(f*beta))
    # dimensionless nucleon charge in the light direction. linearized strong CP tilt.
    sig=A('.050'); qu=A('.48'); k=sig*qu/(mp*(1+qu)**2)
    fs=A('.09'); rN=14*(1-fs)/27-zeta*(fs+6*(1-fs)/27)
    dtheta=A('1e-10')
    Q=cos*(beta+t*M/f*rN)
    Qbox=Q+cos*M/f*k*A(0,dtheta)
    out('sigma radial, theta slope magnitude, alpha nominal, alpha lo hi, absolute lower limit',rN,k,2*Q*Q,(2*Qbox*Qbox).lower(),(2*Qbox*Qbox).upper(),allowed(F,0).lower())
    assert 2*Qbox*Qbox<allowed(F,0)
    # Illustrative isoscalar neglect of nuclear binding. Atom composed of electrons and nucleons.
    efrac=A('.00030'); me=cos*(beta-t*M/f*zeta)
    out('electron dilution for mass fraction .0003, J fourth root MeV',
        (Q-me)*efrac/Q,1000*(dtheta*(1-r*r)*M*v**4/(4*beta*f))**(A(1)/4))
    # CP-odd photon coupling, no independent direct counterterm.
    gg=cos*(A(8)/3-A('1.92'))/(A('137.036')*2*pi*f)
    out('gGeVinv, g/mass enhancement, chiral subtraction uncertainty ratio',gg,
        cos*ma/low.sqrt(),A('.04')/(A(8)/3-A('1.92')))
    assert r>A('.14') and r<A('.16')
    if threshold:
        # continuous contour response for fixed charge 1/3
        for j,L in enumerate((A('54.03390'),A('56.97633'))):
            R=(1-(hc/(L*ma))**2).sqrt()
            out('anchored contour ratio cap, Cmax, degenerate D=U upper TeV at Q=30',
                R,R*T*M*f/(8*beta),((R*T*M*f/(8*beta)*16*pi*pi-12*30000**4-2*1100**4)/9)**(A(1)/4)/1000)
            assert abs(allowed(L,j)-A(1)/3)<A('1e-6')
out('ms hc f',ms,hc,f)
for v in [A('.075'),A('.0755'),A('.076')]:
    run(45000,300000,45000,v)
    run(100000,100000,30000,v,True)
# Include all v in the susceptibility interval.
run(45000,300000,45000,A('.0755','.0005'))
run(100000,100000,30000,A('.0755','.0005'))
def check(name,expected,*clauses):
    s=Solver()
    s.add(*clauses)
    result=s.check()
    print(name,result)
    assert result==expected
    if result==sat:print('witness',*sorted((str(k),str(s.model()[k])) for k in s.model().decls()))
x,y,b,c,E=Reals('x y b c E')
# Normalize quadratic energy in coordinates ms*sigma and ma*Y, negative c.
check('large_mix_minimum',unsat,b>=7,x==1,y==1,E==x*x+y*y-2*b*x*y,E>=0)
check('small_mix_saddle',unsat,b>=0,b<=.16,x*x+y*y>0,E==x*x+y*y-2*b*x*y,E<=0)
check('stiffness_rival',sat,b==8,x>0,x<100,x>b*b)
check('split_phase_rival',sat,b==8,c>0,c<100,1+c>b*b)
# Explicit logarithmic source in an isolated second-stage scalar EFT.
def angular():
    import sympy as s
    z,R,F,P,Q,B,t,X,d,h1=s.symbols("z R F P Q B t X d h1",real=True)
    # P and Q are W' and W'' and can have either sign. U+W has zero first derivative.
    w=P*(z-1)+Q*(z-1)**2/2
    V=h1*(R-F)**2/2+(s.exp(B*R*s.sin(t))-1)*w.subs(z,R**2/F**2)+X*(1+d*(R/F-1))*(1-s.cos(t))
    H=s.Matrix([[V.diff(R,2),V.diff(R,t)/R-V.diff(t)/R**2],[V.diff(R,t)/R-V.diff(t)/R**2,V.diff(R)/R+V.diff(t,2)/R**2]])
    cold={R:F,t:0}
    matrix=s.Matrix([[h1,2*B*P/F],[2*B*P/F,X/F**2]])
    cross=2*B**2*P/F+(d-1)*X/F**3
    deriv=s.Matrix([[B*(6*P+4*Q)/F**2,cross],[cross,2*B*P/F**2]])
    assert all(s.simplify(u)==0 for u in H.subs(cold)-matrix)
    assert all(s.simplify(u)==0 for u in H.diff(t).subs(cold)/F-deriv)
    print('orthonormal Hessian and angular derivative checked')
    a=A('.0755'); X=a**4; B=4*beta/M
    C=(9*100000**4+12*30000**4+2*1100**4)/(16*pi*pi)
    wp0=A(0,A('.052662')*H2*f*f/2)
    w0=A('-2992.89',16)
    # W=w0+wp0*z−(w0+wp0)z²−C z² ln z
    P=-C-wp0-2*w0; Q=-3*C-2*(wp0+w0)
    d=A(0,10)
    j0=-ms**2*(6*P+4*Q)/(32*pi**2*f**2)
    cross=2*B**2*P/f+(d-1)*X/f**3
    delta=-(X/f**2*2*P/f**2+4*P/f*cross)/(32*pi**2)
    j=j0+delta
    ratio=-2*B*P/(ms*a*a)
    jmax=A('1e-10')*X*(1-ratio**2)/(B*f)
    out('P Q radial Jlog full Jlog |correction| upper Jmax Jlog/Jmax',P,Q,j0,j,abs(delta).upper(),jmax,j/jmax)
    assert j/jmax>A('3.7e12') and abs(delta)<A('1.66e-19')
angular()
