"""Trace bounds for scalar kinetic production on a full radial separatrix excursion."""
from flint import arb as A, ctx
import sympy as s
ctx.prec=192
pi=A.pi()
G=A('1555848.307');M=A('2.435e18');f=(A('.938272')*M).sqrt()
H=G**2/(A(3).sqrt()*M);m=A(32).sqrt()*G**2/f
rate=m**3/(32*pi*f**2*H)
def show(tag,*x):print(tag,*[A(y).str(11) for y in x])
u=s.Symbol('u')
P=u**4*(2-u**4)/16
def integ(poly):
    # ds=4du/(u² sqrt(2-u⁴)), out and back. Require endpoint integrability.
    a=A(0)
    for (n,),c in s.Poly(poly,u).terms():
        assert n>1
        t=A(n-1)/4
        a+=A(str(c))*A(2)**(t+A(1)/2)*t.gamma()*pi.sqrt()/(t+A(1)/2).gamma()
    return a
def weights(w):
    # h=lambda*w(u)*du/ds
    sq=w**2*P; d=s.diff(w,u)*P+w*P.diff(u)/2
    return [integ(z) for z in (sq,d**2,sq**2,d.diff(u)**2*P,10*sq*d**2,2*sq**3)]
def moments(coeff,L):
    a,b,c,d,e,g=coeff
    return pi*a*L/2,pi*(b+c*L)*L/8,pi*(d+e*L+g*L**2)*L/32
def bounds(coeff,D,L,N=1):
    m0,m2,m4=moments(coeff,L)
    gain=(D*L.sqrt()).sinh()**2
    C=gain/(1+gain).log()
    fac=N*(m/G)**4/(2*pi**2)
    lo=fac*m2*(m2/m0).sqrt()
    hi=fac*C*(m2*m4).sqrt()
    cutlo=lo-fac*m4/20
    assert hi>lo and cutlo>0
    return cutlo,lo,hi
if __name__=='__main__':
    a=weights(u)
    D=A(2).sqrt()
    show('integrals',*a)
    show('log moments unit',*moments(a,A(1)))
    for L in ['0.001','1','2','4','6','8','10','12','14']:
        r=bounds(a,D,A(L)**2)
        show('lambda truncatedLower lower upper',L,*r)
    # universal conformal benchmark, along fixed radial direction sin(theta)=1
    show('metric only',*bounds(weights(s.Integer(1)),2*A(2).root(4),f*f/(6*M*M)))
    for N in (1,10,100,1000,10**6,10**15):
        l=A(0);r=A(15)
        for _ in range(80):
            k=(l+r)/2
            if bounds(a,D,k*k,N)[2]<A('.95'): l=k
            else:r=k
        show('N lambdaMinNecessary',N,l.union(r))
    for N in [10**12,10**15,10**18]:
        for q in [2,4]:
            L=q/rate
            low,lo,hi=bounds(a,D,L/N,N)
            show('N q L lower20 upper fraction',N,q,L,low,hi)
            assert hi<A('1e-7')
    # Linear energy lost by Hubble work on a fixed excursion.
    show('hubbleLoss',6*H/m*integ(16*P))
