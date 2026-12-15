"""Rigorous Brillouin averages via simple cubic walks, no fitted constants."""
from flint import arb as A, ctx, fmpz
ctx.prec=144

def moments(n):
    # Squared multinomial sum, central binomial and 36^j
    prev,cur,central,den=fmpz(0),fmpz(1),A(1),fmpz(1)
    for j in range(1,n+1):
        num=(10*j*j-10*j+3)*cur-9*(j-1)**2*prev
        assert num%(j*j)==0
        prev,cur=cur,num//(j*j)
        central*=A(4*j-2)/j
        den*=36
        p=A(cur)*central/A(den)
        assert 0<p<1
        yield p

def ticks(x,n=10**9):
    a=(x*n).lower().floor().unique_fmpz()
    b=(x*n).upper().ceil().unique_fmpz()
    return f'{int(a)},{int(b)}'

def integrate(W,P):
    a=2*A.pi()/W if W else A(0)
    m=a*a
    base=A(3)/2+m
    ratio=(3/(2*base))**2
    R=S=T=term=A(1)
    for j,p in enumerate(P,1):
        term*=ratio*(4*j-3)*(4*j-1)/(4*j*(4*j-2))
        R+=term*p
        S-=term*p/(4*j-1)
        if W:T+=(4*j+1)*term*p
    if W:
        # At j=N+i all three positive magnitudes are <= (4N+1+4i)*ratio^(N+i).
        e=ratio**j*((4*j+1)/(1-ratio)+4*ratio/(1-ratio)**2)
        assert e<A(1)/10**18
        R+=A(0,e);S+=A(0,e);T+=A(0,e)
        T/=base*base.sqrt()
    else:
        assert 2*(3*A.pi()).sqrt()**3/(64*A(2).sqrt())<1
        R+=A(0,A(1)/j)
        S+=A(0,A(1)/(j*(4*j-1)))
    R/=base.sqrt()
    S*=base.sqrt()
    I=(R-m*T)/3
    U=(S-m*R)/3
    J=(R-U-(m+1)*I)/2
    assert I>2*J>0
    DB=(I-2*J)/6
    DF=(I+J)/6
    DP=(I-J)/2
    print('moments',W,ticks(S),ticks(R),ticks(I),ticks(J),ticks(DB),ticks(DF),ticks(DP))
    if W:
        KB=(T-2*I)/12
        KF=(2*T-I)/6
        KP=(T-I)/2
        assert KB>DB>0 and KF>DF>0 and KP>DP>0
        speeds=[(1-d/k).sqrt() for d,k in ((DB,KB),(DF,KF),(DP,KP))]
        print('speed',W,*(ticks(x) for x in speeds))
        time=3*I/(4*m)
        space=DP/m
        assert time<3*space
        print('response',W,ticks(S/(m*m)),ticks(space),ticks(time),ticks(-8*A.pi()*space),ticks(time/space))
        lapse=(R-U)/(4*m)
        assert lapse>0
        print("lapse",W,ticks(lapse),ticks((space/time).sqrt()))
        print("primitive",W,ticks(space/2),ticks(time/2),ticks(lapse/2),ticks(-4*A.pi()*space))
    else:
        # K_b ~ log(W)/(3 pi^2), K_f ~ 4 K_b, K_pair ~ 6 K_b.
        F=[3*A.pi()**2*d/n for d,n in ((DB,1),(DF,4),(DP,6))]
        print('F',*(ticks(x) for x in F))

P=list(moments(10000))
for W in (8,16,32,64,0):integrate(W,P)
