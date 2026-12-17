"""Data processing bound from a common squeezed-state kernel."""
from flint import arb as A, ctx
ctx.prec=270
print('W round time n_impossible work_floor 10^12')
for row in open('front.log'):
    w,r,t,*ticks = map(int,row.split())
    G,H,F,d,J,L,O = [A(2*k+1,1)/(2*10**40) for k in ticks]
    k = 1/(2*(G*J).sqrt())
    assert 0<k<1
    a,b = G*(1-k),J*(1-k)
    x = a - 2*H*F+G*F*F
    y = b - 2*O*L+G*L*L
    z = -H*L-O*F+G*F*L
    assert x>0 and x*y>z*z
    B = 4*(a*b*(x*y-z*z)).sqrt()/((a+x)*(b+y)-z*z)
    assert 0<B<1
    lower = (A(19)/100).log()/(2*B.log())
    n0 = int(lower.lower().floor().unique_fmpz())
    assert B**(2*n0)>A(19)/100
    e0 = int((G*n0).lower().floor().unique_fmpz())
    assert e0 < G*n0
    print(w,r,t,n0,e0,'FAIL' if n0>=10**12 else 'OPEN')
