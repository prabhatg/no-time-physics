"""All spectra use GeV. Central inverse coupling inputs, one-loop hard vacuum determinant."""
from flint import arb as A,ctx
import gauge as ga, interval as iv, proton as pr
from math import log
ctx.prec=220
pi=A.pi(); B=16*pi*pi; M=A('2.435e18');f=(M*A('.938272')).sqrt()
beta=1/A(6).sqrt();H2=A('1555848.307')**4/(3*M*M)
S=3*H2*A('.002030978105');E=S*M/(4*beta)
ms=A('9059.32');ma=A('.0755')**2/f
P=ms*ma*M*f/(8*beta)
R=H2*f*f*A('.052662')/2
K=A('54.03390'); L=A('197.32698e-12')/ma
limit=(1-(L/K)**2).sqrt()
def show(label,*vs):print(label,*[A(x).str(11) for x in vs])
def C(d,u,v,q):return (3*(A(d)**4+A(u)**4+A(v)**4+4*A(q)**4)+2*A(1100)**4)/B
def case(D,U,V,Q):
    masses=[1000*t for t in (D,U,V,Q,Q)]+[1100]
    # Use shared objects for equal thresholds in the enclosure.
    tab={m:A(m) for m in masses}
    xc,gap,x,_=ga.run('DUUQQL',masses)
    bracket=['%.13g'%(xc*s) for s in (.99995,1.00005)]
    band=iv.calc('DUUQQL',[tab[m] for m in masses],bracket)
    assert band.contains(A(str(gap))) and abs(band)<A('.25')
    if D==50:assert abs(band)<A('.002')
    row=pr.path(masses)
    tau=pr.lifetime(row); sw=(pr.dW/pr.W)**2
    def evidence(t):
        v=pr.eff/t
        return -v/(1+2*v*sw)-log(1+2*v*sw)/2
    assert abs(tau/pr.lifetime(pr.path(masses,tol=1e-12))-1)<1e-6
    print('D U1 U2 Q, mu x gap lifetime ratio lnZ_SK diff_vs_parent',D,U,V,Q,*['%.10g'%k for k in (*row[:3],tau,pr.ratio(row),evidence(tau),evidence(tau)-evidence(3.54808205e34))])
    c=C(*masses[:4]);lo=(c-R-A('2.01')*E)/P;hi=(c+R+A('2.01')*E)/P
    show('C, force_fraction_at_full, origin_m2_if_no_mix/H2, rho_lo_hi, b_excess_above_positivity',c,2*E/c,2*c/(H2*f*f),lo,hi,2*(c-P-A('2.01')*E)/(3*H2*f*f))
    if lo>1:print('unstable')
    else:
        assert hi<1
        show('linear range um',L/(1-(lo.union(hi))**2).sqrt())
    if D==100:assert hi<limit
    if D==45:assert lo>8
    # QCD illustration only: broken EW thresholds and unenhanced quark masses.
    lam=(A('.30')**27*(A('.00216')*A('.00467')*A('.093')/(A(masses[0])*masses[1]*masses[2]*A(masses[3])**4))**2).root(19)
    show('Lambda7 d chiral_edgeGeV quarticCost',lam,lam**3*sum([*masses[:3],4*masses[3]])/(f*S),lam*f/(10*max(masses)),c/(2*A('1555848.307')**4))
    return c
def pair(p):
    # 2 I in units 3 M0^4/B for the U pair with eigenmasses M0*(1±k*sqrt(1-p+pz)).
    k=A(5)/6
    def parts(z):
        h=k*(1-p+p*z).sqrt()
        w=sum(-2*(1+i*h)**4*(1+i*h).log() for i in [1,-1])
        wp=-p*k*k*sum(i*(1+i*h)**3*(4*(1+i*h).log()+1) for i in [1,-1])/h if h>0 else -14*p*k*k
        return w,wp
    w,v=parts(0);j,l=parts(1)
    return 3*A(300000)**4/B*(2*(w-j)+v+l)
def texture():
    neg=C(50000,0,0,30000)
    show('nonU C, max pair2I',neg,pair(A(1)))
    assert 0==pair(A(0)).mid() or pair(A(0)).contains(0)
    def root(target):
        low=A(0); high=A(1)
        assert pair(low)<target<pair(high)
        for _ in range(142):
            mid=(low+high)/2
            if pair(mid)<target:low=mid
            else:
                assert pair(mid)>target
                high=mid
        return low.union(high)
    p=root(neg)
    k=A(5)/6; h=k*(1-p).sqrt()
    show('tuned p minOrigin maxOrigin dLogDetU',p,300000*(1-h),300000*(1+h),-2*k*k*p/(1-k*k))
    show('endpoint residual',pair(p)-neg)
    assert abs(pair(p)-neg)<A('1e-15')
    for tol in [E*A('.01'),R,limit*P,P]:
        # displacements in 2I. Root on negative side does not exist for thresholds > neg.
        upper=root(neg+tol) if neg+tol<pair(A(1)) else A(1)
        lower=root(neg-tol) if tol<neg else A(0)
        show('tol lo hi width',tol,lower,upper,upper-lower)
    # Actual QCD decoupling test for z=0 where U is heavy.
    gm=A(300000)**2*(1-h*h)
    prod=A(50000)**2*A(550000)*A(30000)**4
    l5=(A('.30')**27*(A('.00216')*A('.00467')*A('.093')*gm/prod)**2).root(23)
    show('Lambda5 d5',l5,l5**3*170000/(f*S))
if __name__=='__main__':
    show('H2 E R P L limit capU_pair_TeV',H2,E,R,P,L,limit,(P*B/6).root(4)/1000)
    original=iv.rhs
    def monotonic(tag,x):
        v=original(tag,x)
        if isinstance(v[0],A):assert v[0]<v[1]
        return v
    iv.rhs=monotonic
    for row in [(45,300,300,45),(100,100,100,30),(50,50,550,30)]:
        case(*row)
    texture()
