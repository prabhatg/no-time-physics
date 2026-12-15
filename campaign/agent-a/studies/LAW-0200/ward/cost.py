"""Bound necessary and sufficient trial and work costs for a binary neutral detector."""
from flint import arb as A, ctx
ctx.prec=360
print('W round time loss_half n_impossible n_sufficient work_floor work_ceiling 10^12')
Q=10**40
for row in open('front.log'):
    w,r,t,g,h,f,d,_,_,_ = map(int,row.split())
    def tick(k):return A(2*k+1,1)/(2*Q)
    G = tick(g)
    p = A(1)/2+tick(d)
    assert G > 0 and A(1)/4<p<A(3)/4
    predicted = tick(f)*(G*tick(f)-2*tick(h))
    assert (predicted/(4*G+2*predicted)).overlaps(tick(d))
    for flag in (0,1):
        b = (p/2).sqrt()+((1-p)/2).sqrt()
        if flag: b = (1+b)/2
        assert 0<b<1
        lower = (A(19)/100).log()/(2*b.log())
        upper = (A(1)/10).log()/b.log()
        n0 = int(lower.lower().floor().unique_fmpz())
        n1 = int(upper.upper().ceil().unique_fmpz())
        assert n0>0 and b**(2*n0)>A(19)/100 and b**n1<A(1)/10
        e0 = int((G*n0).lower().floor().unique_fmpz())
        e1 = int((G*n1).upper().ceil().unique_fmpz())
        assert e0<G*n0 and G*n1<e1
        print(w,r,t,flag,n0,n1,e0,e1, 'FAIL' if 10**12<=n0 else 'PASS' if n1<=10**12 else 'OPEN')
