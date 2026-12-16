from fractions import Fraction as F
from flint import arb as A,acb as C,ctx
ctx.prec=156
a=F(1,4);m=F(199,100);n=m*m;b=(m-F(1,2))**2
D=F(6435,1600);W=F(17,16)
z=sum((s+4*d)*(A(x)/64).expint(1)/3 for x,s,d in [(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)])
def ar(x):return A(str(x))
def cost(t):
    if t>=b:return A(0)
    N,T=ar(n),ar(t)
    def integral(v,ana):
        x=(T-A('.25'))*(1-v)+N*v
        c=1-A('.25')*v*(1-v)
        y=(4*N*c-x*x).sqrt(analytic=ana)
        def atan(w):return ((1+1j*w).log(analytic=ana)-(1-1j*w).log(analytic=ana))/(2j)
        return 2*(atan((2*N*v-x)/y)+atan(x/y))/y
    I=C.integral(integral,0,1,abs_tol=1e-24,rel_tol=1e-24)
    assert I.imag.contains(0) and I.real>0
    lam=ar((n-a-t)**2-4*a*t)
    return I.real**2*lam.sqrt()**3
def factor(N):
    d=A(0)
    for i in range(N):
        x=A(2*i+1)/(2*N);p=2*x*x;E=(1+p*p).sqrt()
        d+=16*E*p*p*x/(N*A.pi()**2*(4*E*E-ar(n))**2)
    return 100*(8/z)**2/(64*A.pi()*ar(m)**3*d)
def tick(v):return int((v*10**14).floor().unique_fmpz())
C0=cost(a)
def two(t):
    assert t>=1
    l=(D-W/t)/(4-1/t);h=W-l
    assert l>0 and h>0 and 4*l+h/t==D
    return ar(l)**2*C0+2*ar(l*h)*cost(t)
if __name__=='__main__':
    print("t lower ticks 1e-14 width/gap for N=6,10,14")
    s={}
    for d in ["0",".0001",".0005",".001",".002",".003",".004",".005",".01",".02",".04",".08",".16"]:
        t=b-F(d)
        u=two(t)
        s[t]=factor(6)*u
        print(t,*[tick(factor(N)*u) for N in (6,10,14)])
    t=min(s,key=s.get)
    print('best',t,s[t])
    print('second pole t=1',tick(factor(6)*two(F(1))))
    assert s[t]<s[b-F('.0001')]<s[b]<factor(6)*two(F(1))
