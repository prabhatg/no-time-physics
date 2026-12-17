from flint import arb as A,ctx
import z3 as z
u,d,h,a,b,c,s,r,t,n,m=z.Reals('u d h a b c s r t n m')
def ask(tag,res,*eqs):
    j=z.Solver()
    j.add(*eqs)
    assert j.check()==res
    print(tag,res)
    if res==z.sat: print(j.model())
ask('mass',z.unsat,c>1,t>=1,c*c*c*t==1)
ask('scale',z.unsat,c>0,t>0,c*c*c*t==1,m>0,m*m==c*t,m*c!=1)
ask('baryons',z.sat,c==5.4,n==1,c*n==5.4)
ask('yield',z.unsat,c==5.4,n<1,c*n==5.4)
ask('asymmetry',z.sat,c==3,n==1.8,c*n==5.4)
ask('entropy',z.unsat,r>=.000002,t<=.00000196,r<=t)
ask('cool',z.sat,r>=.000002,t<=.00000196,r<=t+s,s>=0)
ask('bound',z.unsat,m>=0,t>=0,(m+t/100)**2>(1+z.Q(1,10000))*(m*m+t*t))
for ctx.prec in (160,256):
    def show(tag,*vs):
        print(ctx.prec,tag,*(v.str(11) for v in vs))
    C=A('5.4');u=A('.00216');d=A('.00467');f=A('1511519871');F=A(6000)
    chi=A('.0755')**4;M=A('2.435e18');G=A('1552498.707');slope=A('1.981346346e-15')
    K=A('.1')
    eta0=A('9.906731731e-10')
    P=u*d/(u+d);mn=C*A('.938272');mp=A('.135')/C
    show('C3_muPrime_mdPrime_mpiPrime_mNPrime',C**3,u/C**3,d/C**3,mp,mn)
    # Fit y*(1+eta)=F/f. χ(f)=χ exactly in each copy.
    def S(c):
        mu=K*c
        H=F*(1+(F/mu)**2).sqrt()
        return chi*(c**3/P+1/H)/(1+(F/mu)**2)**(A(1)/9)
    for c in (A(1),C):
        R=(S(A(1))+S(c))*F/f
        eta=slope/(R-slope)
        y=F/(f*(1+eta))
        assert abs((S(A(1))+S(c))*y*eta/slope-1)<A('1e-36')
        show('C_S0prime_eta_y_parentRatio_shellRatio',c,S(c),eta,y,R*eta0/((1+eta0)*slope),4*(G/(4*A.pi()*f))**2/eta)
        # Transverse mass term divided by pivot tilt
        def hessian(c):
            mu=c*K
            xx=S(c)*(y*eta)**2*(2/mu-2*((u+d)/c**3+4*S(c)**(A(1)/3)/3)/(9*mu**2))
            return xx,xx-S(c)*(y*eta)**2*c**3/P
        tilt=A('.01755426009')*G**4/M**2
        show('X_Y_tilt_ratio',*((r+s)/tilt for r,s in zip(hessian(A(1)),hessian(c))))
    T0=A('2.34865e-13')
    cold=A('.4374643e-9')
    pi=A.pi();sv=2*pi**2/45*A('3.91')*T0**3
    T=mp/112
    l=A('.01');k=(1-l*l).sqrt()
    # Worst Boltzmann factor exp(-(k*m_N - μ_B)/T), μ_B=m_N-mπ.
    e=(-(mp-(1-k)*mn)/T).exp()
    cap=1000*(T/l)**3*e/(pi*pi*(1-e)*sv)
    assert cap<A('1e-12')
    for fill in (A(0),A('.99'),A(1)):
        entropy=(1-fill*(1-mp/mn))*cold/T+cap
        xi=(entropy*A('106.75')/37)**(A(1)/3)
        frac=37/A('106.75')*xi**4
        show('fill_entropyBound_xiMax_hiddenOverVisible',fill,entropy,xi,frac)
    # Conservative comoving bound, extending conservative photon H floor through today after release.
    xi=A('.4');Td=mp/20/xi;ad=T0/Td*(A('3.91')/A('10.75'))**(A(1)/3)
    v=(3*mp/20/mn).sqrt()
    ell=A(299792.458)/(A(100)*A('2.46e-5').sqrt())*v*ad*(1/ad).log()
    cross=4*pi/mp**2/mn*A('.389379e-27')/A('1.782662e-24')
    show('Td_ad_v_streamMpc_cross_cm2g',Td,ad,v,ell,cross)
    assert ell<A('.001')
