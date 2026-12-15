"""Canonical purification overlap bound."""
from flint import arb as A,ctx
ctx.prec=300
print('W round time n_impossible work_floor 10^12')
for row,gate in zip(open('front.log'),list(open('probe.log'))[1:],strict=True):
    w,r,t,*ticks=map(int,row.split())
    G,H,F,d,J,L,O=[A(2*i+1,1)/(2*10**40) for i in ticks]
    x=G-2*H*F+G*F*F
    y=J-2*O*L+G*L*L
    z=-H*L-O*F+G*F*L
    a,b=(G*J).sqrt(),(x*y-z*z).sqrt()
    def lifted(s):
        assert s>A(1)/2
        return s+(s*s-A(1)/4).sqrt()
    u,v=lifted(a),lifted(b)
    affinity=4*u*v/(u*u+v*v+(x*J+y*G)*u*v/(a*b))
    assert 0<affinity<1
    low=int(((A(19)/100).log()/(2*affinity.log())).lower().floor().unique_fmpz())
    assert affinity**(2*low)>A(19)/100
    assert low<int(gate.split()[5])
    e0=int((G*low).lower().floor().unique_fmpz())
    assert e0 < G*low
    print(w,r,t,low,e0,'FAIL' if low>=10**12 else 'OPEN')
