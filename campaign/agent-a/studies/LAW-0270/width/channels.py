from flint import arb as A, acb as C,ctx
ctx.prec=160
pi=A.pi();m=A('9059.320649');G=A('1555848.307');MP=A('2.435e18')
f2=A('.938272')*MP
g0=m**3/(32*pi*f2);H0=G**2/(A(3).sqrt()*MP)
def out(label,*v):print(label,*[A(x).str(11) for x in v])
def alpha3(mu):return 1/(A('8.47')+7*(mu/A('91.19')).log()/(2*pi))
# Vacuum triangles in the electroweak-symmetric massless gauge basis
def amp(M):
    t=m*m/(4*M*M)
    if t<1:F=C(t.sqrt().asin()**2)
    else:F=-C(2*t.sqrt().acosh(),-pi)**2/4
    return 2*(t+(t-1)*F)/(t*t),(F-t)/(t*t)
r=A(1100)/m
beta2=1-4*r*r
lf=8*r*r*beta2**A('1.5')
ls=32*r**4*beta2.sqrt()
out('m f Γ₀ H₀ Γ₀/H₀',m,f2.sqrt(),g0,H0,g0/H0)
for M in [1100,30000,100000]:
    a,b=amp(M)
    out('m AF AS',M,a.real,a.imag,b.real,b.imag)
one=A(1)
idx={'D':(one/3,0,one/2),'U':(4*one/3,0,one/2),'Q':(one/6,3*one/2,1),'L':(one/2,one/2,0)}
def bvec(hyb):
    vec=[C(0)]*3
    for f,M in zip('DUUQQL',[100000]*3+[30000]*2+[1100]):
        a,b=amp(M)
        for i,t in enumerate(idx[f]):vec[i]+=t*(a+2*b*(hyb and f in 'DL'))
    return vec
def gauge(hyb,k):
    ell=(m/A('91.19')).log();hi=(m/1100).log()
    shift=one+hyb/2
    a1=1/(A(59)*5/3-(41*ell/6+2*shift*hi/3)/(2*pi))
    a2=1/(A('29.57')-(-19*ell/6+2*shift*hi/3)/(2*pi))
    a3=alpha3(m*k)
    b=bvec(hyb)
    freqs=[a1,a2,a3]
    return freqs,[d*abs(v*a/(2*pi))**2/2 for a,v,d in zip(freqs,b,[1,3,8])]
for h in (False,True):
    print('hybrid',h)
    for k in (one/2,one,2*one):
        al,vec=gauge(h,k)
        ratios=[one,lf,ls,*vec]
        gamma=sum(ratios)*g0;F=[x/sum(ratios) for x in ratios]
        out('scale alphaY alpha2 alpha3',k,*al)
        out('relative aa LL ss YY WW gg',*ratios)
        out('fraction aa LL ss YY WW gg',*F)
        out('Gamma Gamma/H0 e_cross',gamma,gamma/H0,(gamma/H0)**2)
        assert A('.88')<F[0]<A('.89') and A('.009')<F[-1]<A('.015')
a,v=gauge(True,one)
# Gauge thermal masses m_inf² = c T², as a quasiparticle stress.
cL=pi*(3*a[1]+a[0])/4
cs=[cL, cL, 4*pi*a[0]*7/6,4*pi*a[1]*7/6,4*pi*a[2]]
cut=[((m*m/4-mi**2)/c).sqrt() for c,mi in zip(cs,[1100,1100,0,0,0])]
out('thermal_c_L_s_Y_W_g',*cs)
out('blockedAbove_GeV',*cut)
def amp(T):
    if T==0:return one
    return 1+2/((m/(2*T)).exp()-1)
def effective(t,u,coef=one):
    # Lower temperature maximizes phase space, upper maximizes bosonic gain.
    def beta(i):
        b=(beta2 if i<2 else one)-4*coef*cs[i]*(t/m)**2
        if b<0:return A(0)
        assert b>0
        return b.sqrt()
    ratios=[lf*(beta(0)/beta2.sqrt())**3/amp(t),ls*beta(1)/beta2.sqrt()*amp(u)]
    for i,k in enumerate(v,2):
        b=beta(i)
        ratios.append(k*b*((1+b*b)/2)**2*amp(u))
    return ratios
for t in [0,500,1100,3000,4500,5000,6500,9000,11000,12000,14500,15000,16000,30000,537000]:
    rT=effective(A(t),A(t))
    out('T relative_L_s_Y_W_g visibleBRUpper',t,*rT,sum(rT)/(1+sum(rT)))
def envelope(stride,coef):
    upper=A(0);loc=0
    assert all(k/coef.sqrt()<30000 for k in cut)
    for lo in range(0,30000,stride):
        z=sum(effective(A(lo),A(lo+stride),coef))
        assert z<A(".12883")
        if z>upper:upper=z;loc=lo
    out('factor step cell ratioUpper branchUpper',coef,stride,loc,upper,upper/(1+upper))
    assert upper<A('.15')
    return upper
for shift in [A('.5'),one,A(2)]:
    envelope(100,shift)
    cap=envelope(5,shift)
    if shift==1:
        g=A('207.25')
        floor=43*A('10.75')**(one/3)/(7*g**(one/3)*cap)
        out('free_relativistic_DeltaN_min_g207',floor)
        assert cap/(1+cap)<A('.12')
        Tcap=cut[0]
        assert all(k<Tcap or k.overlaps(Tcap) for k in cut)
        ecap=pi*pi*g*Tcap**4/(30*G**4)
        out('pole_only_Tmax_ecap_f_at_H_Gamma',Tcap,ecap,ecap/(g0*(one+lf+ls+sum(v))/H0)**2)
# Portal stress from inherited Higgs profile treated in the unbroken limit.
out('Higgs_rel_limit',4*(125**2*A('.0000126607')/m**2)**2)
# Sudden-decay injection, no erasure except visible entropy.
rat=one+lf+ls+sum(v)
ex=(rat*g0/H0)**2
fL=lf/rat
fg=sum(v)/rat
x=1100*one
for P in [one, A('.4'),A('.01')]:
    # Decay fraction of the total. Allocate all other energy to visible radiation.
    F=1-P+P*(ls+sum(v))/rat
    T=G*(30*ex*F/(pi**2*A('207.25')))**(one/4)
    Y=3*T*P*fL/(2*m*F)
    oh=Y*x*A('2.742e8')
    out('stable_L_P_F_T_Y_Omega_requiredSurvival',P,F,T,Y,oh,A('.12')/oh)
mu=A('.939')*x/(A('.939')+x)
sigma=A('1.1663787e-5')**2*mu**2/(2*pi)*A('.389379e-27')
out('tree_Z_neutron_cm2',sigma)
# Independent Pauli occupation limit for collisionless daughters from rest.
pstar=m*beta2.sqrt()/2;Nmax=8*pstar**3/(6*pi**2)
for et in [one/2,ex,A('1e-8')]:
    bound=Nmax*m/(2*G**4*et)
    out('Pauli_e_pstar_ncap_maxFraction_maxP',et,pstar,Nmax,bound,bound/fL)
    assert bound<A('.001')
out('Pauli_e_at_fL_for_P1',Nmax*m/(2*G**4*fL))
