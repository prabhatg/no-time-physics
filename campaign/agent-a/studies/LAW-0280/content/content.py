from flint import arb as R,ctx
ctx.prec=192
pi=R.pi()
gamma=R.const_euler()
e=R('.00051099895069')
mp=R('1.220890e19')
az=R('137.035999177')
Y=2*(e/mp).log()
# Masses in GeV. n=5 flavors carry sum Q² = 11/3
leptons=[e,R('.1056583755'),R('1.77693')]
up=[R('.00216'),R('1.27')]
down=[R('.00470'),R('.0935'),R('4.18')]
t,W,Z,H=map(R,['172.5','80.37','91.1876','125.2'])
delta=R('.027821')
def fmt(*a):print(*(x if isinstance(x,(str,int)) else x.str(11) for x in a))
def model(k=1,had=False,n=0,mass=1000,ferm=False):
    count=45 if ferm else 1+2*n
    L=mp*(12*pi/(count*R(k))).sqrt()
    def ell(m):return 2*(L/m).log()-gamma
    al=sum(map(ell,leptons))/(3*pi)
    at=4*ell(t)/(9*pi)
    aq=(4*sum(map(ell,up))+sum(map(ell,down)))/(9*pi)
    if had:aq=R('137.035999177')*delta+11*(ell(Z)+R(5)/3)/(9*pi)
    av=R(0) if ferm else -7*ell(W)/(4*pi)
    return L,al+aq+at+av+n*ell(mass)/(3*pi),al,aq,at,av
schemes={'sharp':R(1),'mixed':R(17)/8}
fmt('fermions',*model(ferm=True))
for name,k in schemes.items():
    for h in [False,True]:
        fmt(name,int(h),'L A lep q5 top W',*model(k,h))
        for m in [100,1000,10000]:
            scan=[model(k,h,i,m)[1] for i in range(33)]
            n=next(j for j,a in enumerate(scan) if a>az)
            L,base,*_=model(k,h,n,m)
            root=m*((base-az)*3*pi/(2*n)).exp()
            fmt('extra threshold M,n,A(n−1),A(n),root',m,n,scan[n-1],base,root)
# Direct curvature and charge integrals at calibrated SM and extension points.
# In Feynman gauge at minimal Higgs coupling, each broken vector+ghost+Goldstone
# contributes -3, the nine unbroken generators contribute -4 each.
def curvature(k,n=0,m=1000):
    L=model(k,False,n,m)[0]
    states=[(0,-36+3),(H,1),(Z,-3),(W,-6),(t,6),(m,2*n)]
    states += [(x,2) for x in leptons]+[(x,6) for x in up+down]
    assert sum(b for _,b in states)==1+2*n
    def full(L0):
        b=R(0)
        for x,w in states:
            if x==0:b+=w*L0**2
            else:
                u=(x/L0)**2
                b+=w*(L0**2*(-u).exp()-x**2*u.expint(1))
        def ell(mass):return ((mass/L0)**2).expint(1)
        a=sum(map(ell,leptons))+(4*sum(map(ell,up+[t]))+sum(map(ell,down)))/3-21*ell(W)/4+n*ell(m)
        return b/(12*pi*mp**2),a/(3*pi)
    factors=[1] if k==1 else [R(1)/2,R(2)]
    def mean(L,i):return sum(full(b*L)[i] for b in factors)/len(factors)
    eps=R('1e-27')
    assert mean(L*(1-eps),0)<1<mean(L*(1+eps),0)
    assert abs(mean(L,1)-model(k,False,n,m)[1])<R('1e-28')
    fmt('direct integral relative gravity residual and A',n,mean(L,0)-1,mean(L,1))
# Gaussian evidence via affine y dependence with proper normalized priors
def inside(mean,sd,lo,hi):
    return 1-((mean-lo)/(R(2).sqrt()*sd)).erfc()/2-((hi-mean)/(R(2).sqrt()*sd)).erfc()/2
def logratio(A,s,B):
    a=R(11)/(12*pi)
    d=az-A
    sy=R('.01')
    v=s*s+(a*sy)**2
    h=Y-d*a*sy**2/v
    sd=sy*s/v.sqrt()
    f=inside(Y,sy,-130,-80)*inside(az,R(s),0,B)/B
    return -d*d/(2*v)-(2*pi*v).log()/2+(inside(h,sd,-130,-80)/f).log()
for name,k in schemes.items():
    curvature(k)
    curvature(k,14)
    for h in [False,True]:
        A=model(k,h)[1]
        assert A<100
        for s in [1,5]:
            fmt(name,int(h),'width and lnBF B=300,600',s,*[logratio(A,s,B) for B in [300,600]])
        n=14
        L,A,*_=model(k,h,n)
        # Q^2 weight independent of N at fixed N=14
        added=n+(az-A)*3*pi/(2*(L/1000).log()-gamma)
        fmt(name,int(h),'required sum Q² at 14 copies and 1 TeV',added)
        for n in [13,14,15]:
            L,A,*_=model(k,h,n)
            root=1000*((A-az)*3*pi/(2*n)).exp()
            assert abs(model(k,h,n,root)[1]-az)<R('1e-25')
            ay=R('98.4')-41*(root/Z).log()/(12*pi)
            pole=root*(2*pi*ay/(R(41)/6+R(4*n)/3)).exp()
            assert Z<root<pole<L
            fmt(name,int(h),'root GeV, pole GeV, gravity cutoff GeV',n,root,pole,L)
fmt('hadronic input sensitivity',R('137.035999177')*R(34**2+35**2).sqrt()/1000000)
import z3 as z
def check(key,result,*cons):
    s=z.Solver()
    s.add(*cons)
    r=s.check()
    print(key,r)
    assert str(r)==result
    if r==z.sat:print('witness',sorted((a.name(),str(s.model()[a])) for a in s.model().decls()))
xi,S,b2,b3,Ycharge,extra=z.Reals('xi S b2 b3 Ycharge extra')
check('conformal','unsat',xi*6==1,S==4*(1-6*xi)+45-4*12,S>0)
check('minimal','sat',xi==0,S==4*(1-6*xi)+45-4*12,S>0)
check('singlet weak','unsat',extra>=0,6*b2==-44+24+1,b2>0)
check('singlet color','unsat',extra>=0,b3==-11+4,b3>0)
nn=z.Int('n')
obs=z.Real('A')
# Test all 4 schemes with M=1 TeV to one inverse unit.
bands=[]
for k in schemes.values():
    for h in [False,True]:
        for n in range(33):
            a=model(k,h,n)[1]
            l=int(float(100*a))
            assert l<100*a<l+1
            bands.append(z.And(nn==n,obs*100>=l,obs*100<=l+1))
check('catalogue 1TeV','unsat',z.Or(*bands),obs>=136.03599,obs<=138.03601)
