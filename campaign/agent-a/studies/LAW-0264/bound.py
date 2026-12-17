from flint import arb as A,ctx
ctx.prec=192
pi=A.pi(); B=16*pi*pi; d=2
M=A('2.435e18'); f=(M*A('.938272')).sqrt()
G=A(1555850); H=G**4/(3*M*M)
m=A(1100); n0=(m/f)**2; T=A('.052662')
r=A('.01'); contrast=(1+r)*(1+r).log()+(1-r)*(1-r).log()
coef=A(2).sqrt()*pi**3/16
def out(k,*a):print(k,*[A(z).str(12) for z in a])
def main():
    out('B H² N0 PmaxTree Cauchy contrast',B,H,n0,T*B*H/(4*d),coef,contrast)
    assert coef<A('2.75')
    def bench(mass,gy):
        s=A(mass)**2; w=A(gy)**4/6
        v0=192*w*n0*s/B**3*contrast/(4*H)
        q=B*H/(4*d*n0*s*(1-r))
        # V >= v0[n - a sqrt(n U)]. Complete the square with U/v0.
        # min max(U,V) follows from substitution U,V <= R.
        eps=coef*(q*v0).sqrt()
        scale=(2/((4+eps**2).sqrt()+eps))**2
        out('m g V0 q loss_at_U1 max_floor V_at_U1',mass,gy,v0,q,coef*q.sqrt(),v0*scale,v0*(1-coef*q.sqrt()))
        assert q<A('1.241e-13') and v0*scale>340
        if mass==10**7 and gy=='.36':
            assert v0>548 and v0*scale>548
        if mass==37123000 and gy=='.36':assert v0*scale>7560
    for z in (10**7,37123000):
        for gy in ('.32','.36','.41'):bench(z,gy)
    # A flat zero branch and a common nonzero gap give a separate CW obstruction.
    for gap in [1,1100,30000]:
        out('gap CWfloor/H²',gap,4*d*n0*gap**2/(B*H))
    out('max gap GeV at tree and H²',(T*B*H/(4*d*n0)).sqrt(),(B*H/(4*d*n0)).sqrt())
    # Reverse link pair, A=m0 I, real symmetric off-diagonal B gives tL/N=-1/8 at t=m0²/3
    for z in (0,1,3,10,100):
        out('z Hermitian antiHermitian',z,A(1-z)/(1+z)**2,A(1)/(1+z))
if __name__=='__main__':main()
