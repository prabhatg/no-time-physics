"""Whole-box bound for the interacting completion."""
from flint import arb as R,ctx
ctx.prec=128
def bins():
    with open('desi.txt') as f:
        for row in f:
            if row.startswith('#'):continue
            z,M,sM,D,sD,rho=map(R,row.split()[1:7])
            t=1+z
            assert rho<0
            yield t,M,sM,D,sD,rho
data=list(bins())
def pure(t,j,N):
    if j==2*N:return t*t.log()
    p=R(j)/(2*N)
    return (t-t**p)/(1-p)
def certify(N):
    least=R(10000)
    for j in range(3*N):
        total=R(0)
        for t,M,sM,D,sD,rho in data:
            lo=pure(t,j,N)
            hi=pure(t,j+1,N)*(1+R('.00009')*(t**(4-R(j)/N)-1)).sqrt()
            if M>D*hi:a=M-D*hi
            elif M<D*lo:a=D*lo-M
            else:continue
            total+=a**2/(sM**2+hi**2*sD**2-2*hi*rho*sM*sD)
        assert total>7
        if N==1000:assert total>35
        if total.lower()<least:least=total.lower()
    print('boxes APfloor',3*N,'%.9g'%float(least))
for N in (100,1000):certify(N)
