from flint import arb as A,ctx
ctx.prec=580
B=8*A(2).log()/3
MP=(B/(2*A.pi())).sqrt()
GeV=MP/A('1.22089e19')
e=GeV*A('.00051099895069')
mu=e*A('206.7682830')
alpha=1/A('137.036')
Z=4*A.pi()/alpha
quark=[(A(str(m))*GeV,A(q)/9,3) for m,q in [('.35',4),('.35',1),('.35',1),('1.5',4),('4.8',1),(173,4)]]
visible=[(v,A(1),1) for v in [e,mu,e*A('3477.23')]]+quark

def pr(label,*numbers):print(label,*[A(v).str(13) for v in numbers],flush=True)
def masses(M):return [(4*v*v,n) for v,_,n in visible]+[(4*M*M,5)]
def photon(U):return A(1) if fixed else U
def stress(M,U):
    T=photon(U)/3
    for a,n in masses(M):
        y=(1-a/U).sqrt()
        T+=n*(U*y**3-3*a*(y.atanh()-y))/6
    return T
def charge(M,U,D,S,Q=None):
    J=A(0)
    for m,d,s in [(v,n*r,0) for v,r,n in visible]+[(M,A(D),A(S))]:
        a=4*m*m
        y=(1-a/U).sqrt()
        l=y.atanh()
        if Q is None:
            f=2*(l-y)
            h=f-2*y**3/3
        else:
            r=(1+a/Q).sqrt()
            f=2*(l-r*(y/r).atanh())
            h=(1+a/Q)*f-2*a/Q*(l-y)
        J+=2*d*f+(s-2*d)*h/3
    return J
def rb(fn,l,h,n=80):
    assert fn(l)<0<fn(h)
    for _ in range(n):
        m=(l+h)/2;test=fn(m)
        if test>0:h=m
        else:assert test<0;l=m
    return l.union(h)
def cut(M):return rb(lambda u:stress(M,u)-B,A('.34'),A('.4'))
def root(D,S,f):
    l=A('.001')*GeV;h=A(10)**12*GeV
    # Use two constant U extrema. z decreases strictly in M at each U.
    a=cut(l);b=cut(h)
    lo=rb(lambda m:f*Z-charge(m,a.lower(),D,S),l,h,112)
    hi=rb(lambda m:f*Z-charge(m,b.upper(),D,S),l,h,112)
    M=lo.union(hi)
    U=cut(M.lower()).union(cut(M.upper()))
    assert stress(M,U).overlaps(B) and charge(M,U,D,S).overlaps(f*Z)
    return M,U

def X(q,M,U):
    J=((photon(U)+q)/q).log()/3
    for a,n in masses(M):
        y=(1-a/U).sqrt()
        r=(1+a/q).sqrt()
        J+=n*((1+a/q)*2*(y.atanh()-r*(y/r).atanh())-2*a/q*(y.atanh()-y))/6
    return 1-q*J/B

def gate(p,M,U,pair):
    q=(p*MP)**2
    a=X(q,M,U);b=X(4*q,M,U)
    return b-4*a+3-A('.05') if pair else (a-b)/(a+b)-A('.01')
def production(M):
    en=A(207)
    if 2*M>=en*GeV:return A(0),A(0),A(0)
    b=(1-(2*M/(en*GeV))**2).sqrt()
    unit=4*A.pi()*alpha**2*A(389379365)/(3*en**2)
    return unit*b*(3-b*b)/2,unit*b**3/4,b*en*GeV/(2*M)
def run(D,S,f):
    M,U=root(D,S,f)
    pr('D,S,induced,neutralized,MGeV,U',D,S,f,32+4*D+S,M/GeV,U)
    for pair in (False,True):
        h=rb(lambda x:gate(x,M,U,pair),A('.001'),A('.19'),29)
        pr('relative' if not pair else 'paired',h)
    z=A(16)
    assert U/(A('.19')*MP)**2>z
    assert 4*(1+z/4).log()-(1+z).log()-4*z/(z+4)+z/(z+1)>0
    top=(A(26)/6)*U*U/2+photon(U)**2/6
    nu=top.union(top-sum(n*a*U/4 for a,n in masses(M)))
    pr('nu, conditional causal k/MP',nu,A('.0652038379215')*nu.sqrt().sqrt()/MP)
    # Direct magnetic upper from uncut Dirac and complex scalar slopes
    slope=(A(4)*D/15+A(S)/30)/(M*M)
    pr('delta_a_e,delta_a_mu ceilings',*[alpha*v*v*slope/(3*A.pi()*Z) for v in (e,mu)])
    def bound(q):
        return charge(M.upper(),U.lower(),D,S,q).union(charge(M.lower(),U.upper(),D,S,q))
    em=[bound(A(q)*GeV**2) for q in ('1.81','6.07')]
    da=(em[0]-em[1])/Z
    pull=(10**5*da-440)/A(58**2+43**2+30**2).sqrt()
    pr('OPAL Δα,pull',da,pull)
    pr('alphaQ/alpha 1,10,200GeV,MP',*[Z/((1-f)*Z+bound(v*v)) for v in (GeV,10*GeV,200*GeV,MP)])
    a,b,bg=production(M)
    pr('207GeV pb per charge square Dirac, scalar, total',a,b,a*D+b*S)
    if bg>0:
        pr('at least one survives and both, at ct=0.1,1,10m',*[v for t in [10,1,A('.1')] for p in [(-10*t/bg).exp()] for v in [p*(2-p),p*p]])
    else:assert M>207*GeV/2
    pr('photon z0 fraction plus bare check, UV log',charge(M,U,D,S)/Z+1-f,A(450-(32+4*D+S)+32+4*D+S)/6)
if __name__=='__main__':
    for fixed in [False,True]:
        print('Maxwell fixed at t=1',fixed)
        for D,S in [(5,10),(5,13),(8,16)]:
            for f in [A(1),A('.99')]:run(D,S,f)
    for E,R in [('6.964','3.597'),('7.380','3.550'),('8.380','3.576'),('9.432','3.510'),('9.996','3.497'),('10.330','3.491'),('10.538','3.591')]:
        s=(A(E)*GeV)**2
        val=sum(n*r*(1+2*m*m/s)*(1-4*m*m/s).sqrt() for m,r,n in quark if s>4*m*m)
        assert abs(val/A(R)-1)<A('.1')
        pr('R '+E,val,val/A(R)-1)
