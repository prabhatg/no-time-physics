from rate import rate,A,spec
from flint import ctx
from shell import run
ctx.prec=168
class Bin:
    def __init__(self,B,p):
        self.B=B
        self.s=B*3//4
        self.P=[]
        self.F=[A(0)]
        w=(1-p)**B
        for j in range(B+1):
            self.P.append(w)
            self.F.append(self.F[-1]+w)
            w=w*p*(B-j)/((j+1)*(1-p))
        assert self.F[-1].contains(1) and self.F[-1].rad()<A('1e-22')
    def mass(self,lo,hi):
        lo=max(0,lo);hi=min(self.B,hi)
        return self.F[hi+1]-self.F[lo] if hi>=lo else A(0)
def ceil(x):return int(x.ceil().unique_fmpz())
def floor(x):return int(x.floor().unique_fmpz())
def ratio(B,m,n,lo,hi):
    # Total inverse ratio estimate must be between lo and hi.
    X,Y=[Bin(B,1-(-z/(2*B)).exp()) for z in (m,n)]
    total=A(0)
    for j in range(1,Y.s):
        a=B*(1-(1-A(j)/B)**lo)
        b=B*(1-(1-A(j)/B)**hi)
        total+=Y.P[j]*X.mass(max(1,ceil(a)),min(Y.s-1,floor(b)))
    return total
def D(x,p):return x*(x/p).log()+(1-x)*((1-x)/(1-p)).log()
def length(B,H):
    a=A(1279161)/50000000
    d=A(9801)/50000000
    share=A(234639)/1250000000
    union=a+d-share
    m=2*H*union
    # Check worst-case radii algebraically under count fraction constraints
    low=A(95)/100
    high=A(105)/100
    imin=A(98)/100
    u1,u2=(1-2*(f*m*g/H).sqrt() for f,g in [(low,imin),(high,A(1))])
    v1,v2=(1-2*(f*m*g/H).sqrt() for f,g in [(low,A(4)/10*d/union),(high,A(175)/100*d/union)])
    assert (v2.sqrt()-u1.sqrt())>A(27)/125 and (v1.sqrt()-u2.sqrt())<A(33)/125
    K=Bin(B,1-(-m/(2*B)).exp())
    kl=ceil(B*(1-(-m*low/(2*B)).exp()))
    kh=min(K.s-1,floor(B*(1-(-m*high/(2*B)).exp())))
    assert 0<kl<=kh
    q=d/union
    r=a/union
    assert imin<r and q*7/4<1
    err=sum((-kl*D(z,p)).exp() for z,p in [(imin,r),(q*4/10,q),(q*7/4,q)])
    print('arm K interval, occupancy and conditional success',kl,kh,*ticks(K.mass(kl,kh)),*ticks(1-err))
    return K.mass(kl,kh)*(1-err)
def ticks(x):return floor((x*10**12).lower()),ceil((x*10**12).upper())
if __name__=='__main__':
    H=64*2*A.pi()*rate(spec,'T')/3
    B=8192
    m=H*(A(12)/25)**4
    t=ratio(B,m,m/4,A(4)*(A(9)/10)**4,A(4)*(A(11)/10)**4)
    print('time',*ticks(t))
    x=2*H*(A(1)/4).atanh()/8/(2*A.pi()/3)
    assert all(run(j,10**7)[-2:]==[1,1] for j in range(185,216))
    temp=ratio(B,2*x,x,A(369)/200,A(431)/200)
    print('bath sufficient region',*ticks(temp))
    l=length(B,H)
    print('arm lower certificate',*ticks(l))
    print('joint lower certificate',*ticks(t*temp*l))
    fixed=Bin(128,1-(-m/256).exp())
    print('fixed blank lower 1-1e-12',fixed.mass(0,95)<A('1e-12'))
    for g in [50,1]:
        for path in [0,1]:
            phi=A(g)/100*24/25/(A(2).sqrt() if path else 1)
            v=A(98)/100
            def edge(c):
                z=v*(phi*c/10).sin()
                return (1+z)/(1-z)
            z=v*phi.sin()
            ph=ratio(B,B*(1+z),B*(1-z),edge(9),edge(11))
            print('phase',g,path,*ticks(ph))
