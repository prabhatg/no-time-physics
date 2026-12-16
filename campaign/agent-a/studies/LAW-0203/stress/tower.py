from fractions import Fraction as F
from flint import arb as A,acb as C,ctx
ctx.prec=150
s=[64,0,84,0,2]
f=[0,64,0,11,0]
xi=[F(23,96),0,F(131,504),0,F(1,6)]
c=[a-2*b for a,b in zip(s,f)]
d=[a*(1-6*k)+b for a,b,k in zip(s,f,xi)]
assert d==[-28,64,-47,11,0]
x=[F(2)**(j-1) for j in range(5)]
def moment(v,n,log=False):
    return sum(q*m**n*((j-1) if log else 1) for j,(q,m) in enumerate(zip(v,x)))
assert [moment(c,j) for j in range(3)]==[0,0,0]
assert moment(c,2,True)==moment(d,0)==moment(d,1)==0
assert moment(d,1,True)==8 and moment(c,1,True)==8
assert 243*A(9).log()-128*A(4).log()>0
def tick(a,k=10**8):
    i=(a*k).floor().unique_fmpz()
    assert i is not None
    return int(i)
def flux(h):
    def integrand(t,analytic):
        if not t.real>0:return C('nan')
        y=t*A.pi()
        m=1-y/y.sinh()
        n=2*(y*y.coth()-1)
        return sum((-A(str(u))*t).exp()*(a*m+b*n) for u,a,b in zip(x,s,f))/(t*t*t)
    points=[h,1,8,32,128]
    r=sum(C.integral(integrand,a,b,abs_tol=1e-20,rel_tol=1e-22) for a,b in zip(points,points[1:]))
    tail=2*A(-64).exp()*(150/A(128)**3+150*A.pi()/A(128)**2)
    assert r.imag.contains(0)
    return r.real+A(0,tail)
limit=8*A(2).log()
if __name__=='__main__':
    print("limit,common_limit,B_log_moment",tick(limit),tick(-limit/2),tick(243*A(9).log()-128*A(4).log()),sep=',')
    print("Lambda,vac16pi2,newton6pi,common6pi,mag16pi2,in1percent")
    for L in (4,8,16,64,128):
        h=1/A(L)**2
        def integ(v,n):
            return sum(A(str(a))*(A(str(y))*h).expint(n) for a,y in zip(v,x))/h**(n-1)
        vac=-integ(c,3)
        stiff=integ(d,2)
        common=-integ(c,2)/2
        mag=flux(h)
        assert mag>0
        assert abs(stiff/limit-1)<A('.01') or abs(stiff/limit-1)>A('.01')
        print(L,*(tick(z) for z in [vac,stiff,common,mag]),int(abs(stiff/limit-1)<A('.01')),sep=',',flush=True)
