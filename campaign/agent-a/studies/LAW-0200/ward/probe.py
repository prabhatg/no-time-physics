"""One-quadrature optimization inside the radial comparator family."""
from flint import arb as A,ctx
ctx.prec=300
print('W round time eigenbranch n_impossible n_sufficient 10^12')
for row,gate in zip(open('front.log'),list(open('access.log'))[1:],strict=True):
    w,r,t,*ticks=map(int,row.split())
    G,H,F,d,J,L,O=[A(2*i+1,1)/(2*10**40) for i in ticks]
    x=1-2*H*F/G+F*F
    y=1-2*O*L/J+G*L*L/J
    z=(-H*L-O*F+G*F*L)/(G*J).sqrt()
    disc=((x-y)**2+4*z*z).sqrt()
    m,p=(x+y-disc)/2,(x+y+disc)/2
    assert 0<m<p
    def shift(l): return abs(l/(1+l)-A(1)/2)
    if shift(m)>shift(p):
        chosen,tag=m,'low'
    else:
        assert shift(p)>shift(m)
        chosen,tag=p,'high'
    q=chosen/(1+chosen)
    b=(q/2).sqrt()+((1-q)/2).sqrt()
    assert 0<b<1
    low=int(((A(19)/100).log()/(2*b.log())).lower().floor().unique_fmpz())
    high=int(((A(1)/10).log()/b.log()).upper().ceil().unique_fmpz())
    assert b**(2*low)>A(19)/100 and b**high<A(1)/10
    assert int(gate.split()[3]) < high
    print(w,r,t,tag,low,high,'FAIL' if low>=10**12 else 'PASS' if high<=10**12 else 'OPEN')
