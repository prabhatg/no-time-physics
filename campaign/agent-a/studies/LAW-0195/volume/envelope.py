"""Weak-limit tail constants independent of running binding energy."""
from flint import arb as R,ctx
ctx.prec=120
K=8192
print('k,R0upper1e6,R2upper1e6,gMaxLower1e9')
for k in (1,2,3,4,6,8,32):
    d=R(1)/k
    assert K*d>=4
    limit=[]
    for p in (0,1):
        t=1/(2*d**3*K**2)
        for j in range(1,K+1):
            q=j*d
            a=(1+(q+p)*(q+p)).sqrt()
            b=(1+(q-p)*(q-p)).sqrt()
            s=a+b
            den=s*s-4*(1+p*p)
            assert den>0
            t+=(1/a+1/b)/den
        c=int((t*10**6).upper().ceil().unique_fmpz())
        assert t*10**6<c
        limit.append(c)
    g=2*R.pi()*k*10**12/max(10**6,*limit)
    # 10^9 * 10^-3 ℓ / (Rmax / 10^6)
    l=int(g.floor().unique_fmpz())
    assert l<g and l>0
    print(k,*limit,l,sep=',')
