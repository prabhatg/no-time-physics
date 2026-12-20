"""Arb bounds for one detector's random Johnston link field, no random draws."""
from flint import arb as A,ctx
ctx.prec=512
pi=A.pi()
alp=pi/24
ell=A('1.616255e-35')/3
def text(*nums):
    return ' '.join(x.str(15) for x in nums)
def calc(a,L,ell,exact=False):
    p=(a/L)**2/4
    M=pi*A(6).sqrt()/8*a**3/(L*ell**2)*(1+a/(2*L))
    d=(2/L+4/a)*ell**2/(2*alp*A(6).sqrt()*L)
    floor=1-d
    top=A(1)
    print('L a ell',text(L,a,ell))
    print('reference count M, bias bound d',text(M,d))
    if exact:
        # Independent integral of the finite shell mean by Taylor upper and lower polynomials.
        assert a==L==1
        rho=ell**(-4)
        mu=A(0)
        term=A(1)
        for j in range(514):
            z=A(0)
            for i,coef in enumerate((1,-2,1)):
                # Integral of v^(2j+2-i) from 1 to 2 and u^(2j+i) from 0 to 1/4.
                w=2*j+3-i
                h=2*j+1+i
                z+=A(coef)*(2**w-1)/(w*h*4**h)
            mu+=term*pi*p/2*rho*z
            term*=(-alp*rho)/(j+1)
            if j==512:high=mu
        mu=mu.union(high)
        assert mu>M*floor and mu<M
        floor=top=mu/M
        print('exact integral enclosure for count',text(mu))
    # q bounds the comparable-pair subtraction in units of M.
    x=a/(L+a)
    q=3*x*x-2*x**3
    assert floor>q
    lo=((floor-q)/M).sqrt()/top
    hi=((top+48*A(2).sqrt()*a/L)/M).sqrt()/floor
    phi=ell**2/(2*pi*A(6).sqrt())*M
    print('mean field lower upper',text(phi*floor,phi*top))
    print('relative SD lower upper',text(lo,hi))
    if not exact:
        assert hi<A('1e-3')
        print('Chebyshev probability upper at .001',text(hi*hi*10**6))

for a,L in [('1e-3','1'),('1e-6','1'),('1e-9','1'),('1e-15','1e-15')]:
    calc(A(a),A(L),ell)
for n in (256,1024,4096):
    print('additional finite-density test',n)
    calc(A(1),A(1),1/A(n).sqrt().sqrt(),True)
