from old import A, B, MP, GeV, Z, pr, visible, charge
pi=A.pi(); mZ=A('91.1876');top=A(173); alphaZ=A('.1180')
cms=A('1600.5')
def inverse(E,scalar=False,gauge=True,five=False):
    b=A(1) if scalar else A(2)/3
    value=1/alphaZ+((11*gauge-5*b)*(E/mZ).log()-b*(E/top).log()*(not five))/(2*pi)
    assert value>0
    return value
for gauge in [False,True]:
    for scalar in [False,True]:
        for five in [False,True]:
            a=1/inverse(cms,scalar,gauge,five); d=a/A('.0821')-1
            print('YM,triplet scalar,freeze5,pass',gauge,scalar,five,abs(d)<A('.05'))
            pr('alpha(1600.5),relative miss,alpha(10000)',a,d,1/inverse(10000,scalar,gauge,five))
def heavy(U,N):
    cutoff=U.sqrt()/GeV
    return cutoff*(-2*pi*inverse(cutoff)/N).exp()
def inv(U,k,M,N,m):
    # T bounds via 1-3a/(2t) <= beta^3 <= 1 for t>=a
    rows=[(v,n) for v,_,n in visible]+[(M*GeV,k),(m*GeV,3*N)]
    main=U*(A(3)+A(21+k+3*N)/6)
    loss=A(0)
    for v,n in rows:
        a=4*v*v;assert U>a
        loss+=n*a*(1+A(3)/2*(U/a).log())/6
    return main-loss,main
def electric(U,k):
    l=A('.001');h=A('1e12')
    for i in range(100):
        m=(l+h)/2
        diff=charge(m*GeV,U,k,2*k)-Z
        if diff>0:l=m
        else:assert diff<0;h=m
    assert charge(l*GeV,U,k,2*k)>Z>charge(h*GeV,U,k,2*k)
    return l.union(h)
for k in [5,6]:
    for N in range(6,17):
        lo=B/(A(3)+A(21+k+3*N)/6)
        hi=lo*(1+A('1e-12'))
        # M_c = const * Lambda^(1-7/N)
        m=heavy(lo,N).union(heavy(hi,N))
        M=electric(lo,k).union(electric(hi,k))
        assert inv(hi,k,M,N,m)[0]>B
        assert inv(lo*(1-A('1e-18')),k,M,N,m)[1]<B
        print('k N sign-change threshold>1600 >10TeV <1e15',k,N,N>7,m>1600,m>10000,m<A('1e15'))
        pr('cutoff/MP charged GeV formal colored GeV',lo.union(hi).sqrt()/MP,M,m)
        if m>1600:
            assert m<lo.sqrt()/GeV
            def inv10():
                return inverse(10000)-N*(10000/m).log()/(2*pi) if m<10000 else inverse(10000)
            pr('above-turn b, alpha(10000)',7-N,1/inv10())
# Follow-up holdout. Massive stress deficit over uniform lies between zero and 1e-12 B.
# Therefore uniform X encloses real X with width 1e-12 after normalization.
for k,N in [(5,10),(6,10),(6,16)]:
    lo=B/(A(3)+A(21+k+3*N)/6)
    U=lo.union(lo*(1+A('1e-12')))
    def flat(q):
        return 1-q/U*(1+U/q).log()+A(0,A('2e-12'))
    def target(p,pair):
        x=(MP*p)**2
        a=flat(x);b=flat(4*x)
        return b-4*a+3-A('.05') if pair else (a-b)/(a+b)-A('.01')
    def cross(pair):
        l=A('.001');h=A('.15')
        for _ in range(29):
            mid=(l+h)/2
            if target(mid,pair)>0:h=mid
            elif target(mid,pair)<0:l=mid
            else:break
        assert target(l,pair)<0<target(h,pair)
        return l.union(h)
    nu=U*B*(A('.5')+A(0,A('2e-12')))
    pr(f'k={k} N={N} relative paired causal',cross(False),cross(True),A('.0652038379215')*nu.sqrt().sqrt()/MP)
