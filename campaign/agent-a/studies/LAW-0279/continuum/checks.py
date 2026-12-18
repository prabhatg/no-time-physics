"""Conditional positive Dirac loop control. Direct proper-time evaluations and Gaussian bounds."""
from flint import arb as R,ctx
ctx.prec=240
pi=R.pi()
gamma=R.const_euler()
m=R('.00051099895069')
mp=R('1.220890e19')
Ay=R('137.035999177')
Y=2*(m/mp).log()
def fmt(*a):
    print(*(x if isinstance(x,(str,int)) else x.str(12) for x in a))
schemes={'sharp':(1,R(1)),'mixed':(1,R(17)/8),'sterile':(2,R(1))}
def point(n,sch,y=Y):
    f,K=schemes[sch]
    u=(6*pi/(n*f*K)).log()-y
    return u,n*(u-gamma)/(3*pi)
def ab(n,sch,u):
    f,K=schemes[sch]
    factors=[R(1)] if sch!='mixed' else [R(1)/2,R(2)]
    j0=j1=0
    for b in factors:
        x=(-u).exp()/b**2
        E=x.expint(1)
        j0+=E
        j1+=(-x).exp()/x-E
    return n*j0/(3*pi*len(factors)), (6*pi*len(factors)/(n*f*j1)).log()
fmt('CODATA ln(Gm²) Gm²',Y,Y.exp())
assert 77<point(48,'mixed',R(-80))[0] and point(1,'sharp',R(-130))[0]<133
assert (R(6)*pi/96*R(80).exp())*R('1e-28')>150
assert 4*R(-77).exp()<R('1e-32')
assert 48*(R('1e-28')+R('1e-32'))/(3*pi)<R('1e-26')
for sch in schemes:
    print('scenario',sch,'N Λ/GeV m/Λ A 1/e² residual')
    for n in range(1,49):
        u,A=point(n,sch)
        a0,y0=ab(n,sch,u)
        a1,y1=ab(n,sch,u+R('1e-28'))
        assert y0>Y>y1
        assert a0>A and a1<A+R('1e-26')
        if n in [1,8,12,13,16,24] or n<=24 and sch=='sharp':
            fmt(n,m*(u/2).exp(),(-u/2).exp(),A,A/(4*pi),A-Ay)
u,A=point(8,'sharp')
for k in [R(1)/2,R(1),R(2)]:
    a,y=ab(8,'sharp',u+2*k.log())
    fmt('cutoff factor A 1/e² inverse G GeV²',k,a,a/(4*pi),m**2*(-y).exp())
# All inputs in each likelihood are independent. Normalized truncated free prior.
def inside(mean,sd,lo,hi):
    return 1-((mean-lo)/(R(2).sqrt()*sd)).erfc()/2-((hi-mean)/(R(2).sqrt()*sd)).erfc()/2
def gauss(n,sch,sy,sa):
    a=R(n)/(3*pi)
    u,A=point(n,sch)
    d=Ay-A
    v=sa**2+(a*sy)**2
    # conditional y | measured A,y in the affine model
    h=Y-d*a*sy**2/v
    s=sy*sa/v.sqrt()
    if sa>R(".1"): assert -129<h<-81
    # any |A-Ay|<1000 on the prior support
    rem=R('1e-26')*(1000+R('1e-26'))/sa**2
    assert rem<R('1e-7')
    exact=-(d**2)/(2*v)-(2*pi*v).log()/2+(inside(h,s,-130,-80).log() if sa>R(".1") else 0)
    return exact+R(0,rem)
for sy,sa in [(R('.01'),R(1)), (R('.01'),R(5)), (R('.000023'),R('.000000021'))]:
    fmt('widths',sy,sa)
    for sch in schemes:
        stats=[gauss(n,sch,sy,sa) for n in range(1,49)]
        for N in [24,48,8]:
            vals=stats[:N] if N!=8 else stats[7:8]
            ref=max(vals,key=float)
            z=ref+(sum((l-ref).exp() for l in vals)/len(vals)).log()
            result=[]
            for top in [300,600]:
                f=inside(Y,sy,-130,-80)*inside(Ay,sa,0,top)/top
                ratio=z-f.log()
                result.append(ratio)
                if sa<R('.001'):assert ratio< -1000000
            fmt('upper only' if sa<R('.1') else 'enclosure',sch,N,'lnBF at A widths 300 600',*result)
            if sa>R('.1') and N==24:
                fmt('BF300',result[0].exp())
# Check integer catalogues using outward coarse envelopes from Arb.
import z3 as z
n,A=z.Int('n'),z.Real('A')
for sch in schemes:
    solver=z.Solver()
    tests=[]
    for i in range(1,49):
        _,a=point(i,sch)
        k=int(100*float(a))
        assert k < a*100 and 100*(a+R('1e-26')) < k+1
        tests.append(z.And(n==i,100*A>=k,100*A<=k+1))
    solver.add(z.Or(tests), A>=136,A<=138)
    st=solver.check()
    assert st==z.unsat
    print(sch+'-integer-at-central-G',st)
# Allow one effective charge renormalization for 8 copies.
_,a8=point(8,'sharp')
assert 8771<100*a8<8772
q=z.Real('q')
s=z.SolverFor('QF_NRA')
s.add(q>1,q<1.3,100*A>8771,100*A<8772,A*q**2==z.RealVal('137.035999177'))
assert s.check()==z.sat
print('free-charge-control',s.check())
