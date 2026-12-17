from flint import arb as A,ctx
# Table 11.4, λ in µm, positive limit, absolute limit, best fit, error, chi²
rows = [
(18,'49.4','39.2','18.9','12','272.27'),
(20,'26.3','21','10.1','6.47','272.34'),
(22,'15.4','12.4','5.91','3.83','272.41'),
(25,'7.90','6.40','3.03','2','272.50'),
(28,'4.51','3.73','1.75','1.17','272.59'),
(32,'2.56','2.08','.963','.661','272.71'),
(35,'1.77','1.45','.663','.464','272.81'),
(40,'1.06','.877','.394','.286','272.97'),
(45,'.699','.585','.257','.194','273.13'),
(50,'.494','.419','.179','.142','273.30'),
(56,'.350','.300','.124','.104','273.49'),
(63,'.251','.218','.0862','.078','273.71')]
def out(tag,*args):
    print(tag,*(v.str(10) for v in args))
def at(x,i):
    for a,b in zip(rows,rows[1:]):
        if a[0]<x<b[0]:
            t=(x/a[0]).log()/(A(b[0])/a[0]).log()
            if i==5:return A(a[i])+t*(A(b[i])-A(a[i]))
            return A(a[i])*(t*(A(b[i])/A(a[i])).log()).exp()
    raise ValueError(x)
def crossing(x,y,b,c):
    return A(x)*((A(y)/x).log()*(1/(3*b)).log()/(c/b).log()).exp()
for ctx.prec in [128,192]:
    print('bits',ctx.prec)
    hc=A('6.62607015e-34')*299792458*10**9/(2*A.pi()*A('1.602176634e-19'))
    F=(A('2.435')*A('.938272')).sqrt()
    out('hc_meV_um,f9,B_loglog,B_logalpha_linear_range',hc,F,
        crossing(37,A('39.47'),A('1.18'),A('.923')),
        37+A('2.47')*(1/(3*A('1.18'))).log()/(A('.923')/A('1.18')).log())
    for i,j in [(1,10),(2,9)]:
        x,y=rows[j][0],rows[j+1][0]
        b,c=A(rows[j][i]),A(rows[j+1][i])
        L=crossing(x,y,b,c)
        Llin=x+(y-x)*(A(1)/3-b)/(c-b)
        out('col'+str(i)+'_limit_um,m_meV,linear_um',L,hc/L,Llin)
        assert x<L<y
        for sign in [-1,1]:
            # printed .35, .3 may be rounded only to two or one places;
            # report both a 3-decimal design stress and a coarser one
            e=sign*A('.0005')
            out('round3_L',crossing(x,y,b+e,c+e))
            if i==1:out('coarse_L',crossing(x,y,b+10*e,c+e))
        for n in [1,2]:
            for u in [A(75),A('75.5'),A(76)]:
                K=A(n).sqrt()*u**2/1000
                fmax=K*L/hc
                assert fmax>F
                out('n'+str(n)+'_chiRoot,fmax9,lambda_fixed,gap_fixed',u,fmax,hc*F/K,3*at(hc*F/K,i))
                for low in [A('.8'),A(1),A('1.5')]:
                    lam=hc*low/K
                    out('low9,mmax,lam_min,alpha_gain,SN_gain,SN_rate_gain',low,K/low,lam,3*at(lam,i),fmax/low,(fmax/low)**2)
                if i==2 and n==1:
                    # A monotone interpolant is insufficient within [50,56].
                    assert 50<hc*F/K<56
                    assert K*50/hc<F<K*56/hc
                    out('monotone_only_F_bound9',K*50/hc,K*56/hc)
    for n in [1,2]:
        for low in [A('.8'),A(1),A('1.5'),F]:
            lam=hc*low/(A(n).sqrt()*A('75.5')**2/1000)
            a,s,ch=[at(lam,i) for i in [3,4,5]]
            # same range ratio, and relative to table minimum
            N=ch+(a/s)**2
            T=ch+((A(1)/3-a)/s)**2
            out('n'+str(n)+'_f9,lam,mu,sigma,chiMin,chi0,chiThird,Lthird/Lzero,Lthird/Lbest',low,lam,a,s,ch,N,T,((N-T)/2).exp(),((A('271.71')-T)/2).exp())
