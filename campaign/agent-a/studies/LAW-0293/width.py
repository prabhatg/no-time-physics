"""Tree width per polarization with Arb Simpson enclosures. b=1/2."""
from flint import arb as A, arb_series as S, ctx
ctx.prec=176
ctx.cap=5
def out(*xs):
    print(*(x.str(12) if isinstance(x,A) else x for x in xs))
def integrate(k,h,N):
    c=1+h
    m=(c+A(1)/2-(h*h+c+A(1)/4).sqrt()).sqrt()
    assert k>2*(1+2*h).sqrt()
    def pieces(x):
        y=k-x
        r=(x*x+h*h).sqrt()
        t=(y*y+h*h).sqrt()
        transverse=(y*r+x*t)/k-c-(r-t)*(r-t)/(4*k*k)
        overlap=(1+(h*h-x*y)/(r*t))/2
        return transverse,overlap
    lo=k/2; hi=k-m
    assert pieces(lo)[0]>0 and pieces(hi)[0]<0
    for _ in range(115):
        mid=(lo+hi)/2
        q=pieces(mid)[0]
        if q>0:lo=mid
        else:
            assert q<0
            hi=mid
    end=lo.union(hi)
    def f(x):
        p,g=pieces(x)
        return p*g
    # Integrate from k/2 to the collinear root; ball uncertainty includes endpoint.
    w=(end-k/2)/N
    total=A(0)
    for j in range(N):
        a=k/2+w*j; b=a+w
        avg=(f(a)+4*f((a+b)/2)+f(b))/6
        # Simpson panel error w^5 f'''' /2880 = w^5 [x^4]f /120
        rem=abs(f(S([a.union(b),1]))[4])*w**5/120
        total+=w*avg+A(0,rem)
    return (k-end),total/(4*A.pi()*k*k)
lead=3/(400*A.pi()*A(23).sqrt())
out('threshold coefficient',lead)
for k in map(A,('4.000001','4.001','4.1','5','8','32')):
    x,r=integrate(k,A('1.5'),1024)
    assert r>0
    out('K min_energy width/e² ratio_to_leading',k,x,r,r/((k-4)*(k-4).sqrt()*lead))
for j in (0,1,3,5,8,12):
    h=A('1.5')/2**j
    x,r=integrate(A(5),h,1024)
    assert r>0
    out('j threshold width/e² scaled_by_h^-2',j,2*(1+2*h).sqrt(),r,r/h**2)
print('h=0: R(E)=E and overlap identically zero')
