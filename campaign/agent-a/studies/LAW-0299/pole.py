"""Certified zero-field, normalized Weyl and unnormalized neutral strengths."""
from flint import arb as R, ctx
from fractions import Fraction
ctx.prec=160
m=16
peak=lambda r:max([(r-s)*(s+1) for s in range(r+1)])
assert max(peak(r) for r in range(2*m+1))==m*(m+1)
print('residual norm squared bound',Fraction(peak(2*m),m))
for L in [16,32,64,128]:
    p=2*R.pi()/L
    E,t=p.sin(),1-p.cos()
    assert 0<t<1 and 0<E
    for N in [1,2,4]:
        S=sum(t**(2*j) for j in range(N))
        c=t**N/S.sqrt()
        assert c<=t if N>1 else (c-t).contains(0)
        r=c/E
        # Deficits of lower bounds relative to one; lower bounds below 0 are vacuous.
        a=100*r*r
        first=(10*r+(2-2/S.sqrt()).sqrt())**2 if N>1 else a
        pair=(2+25*(m+1))*r*r
        print('L N E c single_deficit first_deficit singlet_deficit',L,N,*(v.str(12) for v in (E,c,a,first,pair)))
        if L==32 and N==2:
            assert a<R('.00036') and first<R('.0015') and pair<R('.00154')
        if L==128 and N==1:assert pair<R('.258')
