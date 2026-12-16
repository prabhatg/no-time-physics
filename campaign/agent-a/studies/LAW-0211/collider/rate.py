from flint import arb as A,ctx
ctx.prec=192
pi=A.pi()
alpha=1/A('137.036')
# h c/(2pi) in GeV m, 1 pb = 10^-40 m²
pb=(A('6.62607015e-34')*299792458/(2*pi*A('1.602176634e-10')))**2*10**40
def pr(label,*values):
    print(label,*[x.str(11) for x in values])
def point(E):return 4*pi*alpha**2*pb/(3*E**2)
def production(m,E):
    b=(1-4*m*m/E**2).sqrt()
    d=b*(1+2*m*m/E**2)
    s=b**3/4
    t=5*(d+2*s)
    assert (2*t).overlaps(15*b)
    return b,t,d*point(E),s*point(E),t*point(E)
obs,st,sy,sm=map(A,('17.316','.212','.083','17.482'))
experimental=(st*st+sy*sy).sqrt()
tot=(experimental**2+(A('.0026')*sm)**2).sqrt()
cap=obs-sm+2*tot
slack=obs-sm+2*(st+sy+A('.0026')*sm)
pr('pb per GeV^-2, point207, point206.6',pb,point(A(207)),point(A('206.6')))
pr('err_exp err_total max_add_exp max_add_total linear_cap',experimental,tot,obs-sm+2*experimental,cap,slack)
for m in [A('53.93618 +/- .00001'),A('88.34784 +/- .00001')]:
    pr('mass GeV',m)
    assert m>45 and m<100
    b,t,d,s,k=production(m,A('206.6'))
    pr('OPAL beta Rtotal fermion scalar total pb',b,t,d,s,k)
    pr('fermion and scalar factor over limit per species',d/A('.024'),s/A('.028'))
    pr('max transfer per species, then five fermions or ten scalars',
       A('.024')/d,A('.028')/s,A('.024')/(5*d),A('.028')/(10*s))
    assert d>A('.024') and s>A('.028')
    b,t,d,s,k=production(m,A(207))
    pr('LEP207 beta Rtotal fermion scalar total pb',b,t,d,s,k)
    pr('effective hadronic max experimental, combined, linear, combined with Z',
       (obs-sm+2*experimental)/k,cap/k,slack/k,cap/k*26/25)
    assert k*25/26>slack
    def F(E):
        if E<2*m:return A(0)
        b=(1-4*m*m/E**2).sqrt()
        return 15*(b.atanh()-b)
    pr('mean R full filter', (F(A(207))-F(A(130)))/(2*(A(207)/130).log()))
for c in [A(1),A('.9'),A('.5'),A(0)]:
    R=(A('3.27779')-A('7.5')*(1-c)).max(A(0))
    pr('coverage mean_floor covered_contribution_pb',c,R,R*point(A(207)))
