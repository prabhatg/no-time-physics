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

# Adapted from LAW-0200/balance. Include P=<rho^-5> and split sectors.
P=list(moments(10000))
def avg(a,x):
    m=a*a*x
    base=A(3)/2+m
    q=(3/(2*base))**2
    R=S=T=U=b=A(1)
    for j,p in enumerate(P,1):
        b*=q*(4*j-3)*(4*j-1)/(4*j*(4*j-2))
        R+=b*p
        S-=b*p/(4*j-1)
        T+=(4*j+1)*b*p
        U+=(4*j+1)*(4*j+3)*b*p/3
    # At j=N+1 all terms majorized by (4j+3)^2 q^j. Geometric thereafter.
    j+=1
    tail=q**j*(4*j+3)**2/(1-q*((4*j+7)*A(1)/(4*j+3))**2)
    assert 0<tail<A('1e-16')
    R=(R+A(0,tail))/base.sqrt()
    S=(S+A(0,tail))*base.sqrt()
    T=(T+A(0,tail))/(base*base.sqrt())
    U=(U+A(0,tail))/(base**2*base.sqrt())
    I=(R-m*T)/3
    J=(R-(S-m*R)/3-(m+1)*I)/2
    cb=(R-2*m*T+m*m*U)/8
    assert cb>0
    return S,I,J,T,cb
def tick(x):
    a=(x*10**8).floor().unique_fmpz()
    assert a is not None
    return int(a)
for W in [8,16,32,64]:
    a=2*A.pi()/W
    f,i,j,t,c=avg(a,A(1))
    for d in [-4,-1,0,1,4]:
        b,I,J,T,C=avg(a,(1+A(d)/32)**2)
        rho=2*(b-f)/a**4 if d else A(0)
        K=(2*t-i+T-2*I)/6
        D=(i+j+2*I-4*J)/6
        time=(3*i/4+2*(C-c))/a**2
        assert K>D>0 and time>0 and (d==0 or rho*d>0)
        print(W,d,*map(tick,[rho,(1-D/K).sqrt(),A.pi()**2*D/2,time,-8*A.pi()*time/3]))
