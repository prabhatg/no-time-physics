from flint import arb as A, ctx
ctx.prec=160
pi=A.pi()
M=A('2.435e18')
G=A('1555848.307')
H=G**2/(3*M**2).sqrt()
f=(M*A('.938272')).sqrt()
R=A('.95')
V=(1-R**4)**2
v=G**2*(2*(1-V)).sqrt()
L=f/200
T=L/v
def show(n,*x):print(n,*[A(i).str(10) for i in x])
def spectrum(y,g=0,rate=1):
    T=L/(rate*v)
    a=y*L*T
    b=(a*a+A(g)**2*a).sqrt()
    NF=(pi*a).sinh()**2
    NB=(pi*(a*a-A('.25')).sqrt()).cosh()**2 if a>A('.5') else (pi*(A('.25')-a*a).sqrt()).cos()**2
    factor=(NB+NF)/(pi*pi*(T*G)**4)
    if a<1:
        # ω=k at b=0 upper bounds the energy integral after changing variable to ω
        emax=factor*3*A(3).zeta()/(2*pi**4)
        show('small upper A, energy, with loop budget',a,emax,emax*A('1.6')*pi**2/y**2)
        assert emax*A('1.6')*pi**2/y**2 < A('.565')
        return
    E,P=A(0),A(0)
    for i in range(1,9):
        s=2*pi*i
        x=s*b
        F=4*i*b**2/s**2
        K=x.bessel_k(2)
        dp=F*K
        de=3*dp+F*x*x.bessel_k(1)
        P+=dp
        E+=de
    q=A(9)/8*(-2*pi*b).exp()
    E=(E+(de*q/(1-q)).union(0))*factor
    P=(P+(dp*q/(1-q)).union(0))*factor
    show('y gap a Nb0 Nf0 E P/E',y,g,a,NB/(pi*b).sinh()**2,NF/(pi*b).sinh()**2,E,P/E)
    nmax=int(float(A('1.6')*pi**2/y**2))
    assert y*y*nmax<A('1.6')*pi**2<y*y*(nmax+1)
    hits=[n for n in range(1,nmax+1) if E*n>A('.954746') and E*n<A('.984613')]
    print('nmax',nmax,'hits',hits)
    show('loop budget Emax',E*nmax)
    return E,P,hits
if __name__=='__main__':
    show('f L v T HT',f,L,v,T,H*T)
    spectrum(100000/f)
    for y in map(A,['.1','.3','.5','1']):
        for g in ['0','.5','1']:
            spectrum(y,g)
