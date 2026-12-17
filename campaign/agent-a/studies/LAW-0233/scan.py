from kinetic import *
def row(F,q,**opts):
    K,V,J,*_=system(F,q,**opts)
    a=m.eigsy(K,eigvals_only=True)
    g=m.eig(K**-1*V/q**2,left=False,right=False)
    skew=max(map(abs,m.eig(K**-1*J/q,left=False,right=False)))
    return [a[0],*sorted(map(m.re,g)),max(abs(m.im(t)) for t in g),skew]
def schur(A):return A[:2,:2]-A[:2,2:]*A[2:,2:]**-1*A[2:,:2]
print('F q min kinetic, four Re restoring/q², max abs Im, skew radius/q, relative kinetic discrepancy')
for F in map(z,['.01','1','10','100','1000','10000','100000','300000','1000000']):
    B,H,_,leaves,sol=bg(-m.log(F)/4,m.dps)
    y=m.diag([1/a for a,n,E in leaves])
    print('F E/p H C_L C_R principal grav² and sound²',fmt([F,F*(EL+ER)/p,H,*sol[8:10],*speeds(F),*[(n/a)**2/3 for a,n,E in leaves]]))
    for q in map(z,['.01','.1','1','10','100','1000','10000']):
        K=system(F,q)[0]
        error=m.norm(K-kinetic(F,q))/m.norm(K)
        assert error<z('1e-15')
        print(fmt([F,q,*row(F,q),error]))
    q=z('1e5')
    K,V,*_=system(F,q)
    errors=[m.norm(4*y*schur(Q)*y/(p*B**7)-target)/m.norm(target) for Q,target in zip((K,V/q**2),principal(F))]
    print('gravity residuals',fmt(errors))
    assert max(errors)<z('.0001')
for F in [1,1000,1000000]:
    for omission,frozen in [(True,False),(False,True)]:
        print('omit lapse-volume,freeze',omission,frozen,F,fmt(row(F,z(10000),omit=omission,frozen=frozen)))
    for q in map(z,['.01','100','10000']):
        values=[]
        for m.dps,step in [(72,'1e-14'),(72,'1e-18'),(90,'1e-21')]:
            values.append(row(F,q,step=step))
        m.dps=72
        err=max(abs(a-b)/(1+abs(b)) for v in values[:2] for a,b in zip(v,values[-1]))
        print('precision',F,q,m.nstr(err,5))
        assert err<z('1e-9')
