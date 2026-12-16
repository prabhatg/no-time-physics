from proof import A,C,ctx,F,arb,log,triangle,z0,j
from reconstruct import r as residues
ctx.prec=200
m=A('1.99');n=m*m
J=14
def moments(mu):
    modes=[(4,0,1/(8*A.pi()**2),True)]
    for a,b,k in [(mu,mu,0),(mu,F(1),1),(F(1),F(1),2)]:
        w=(1+int(k==1))*(8*triangle(j,a,b)/z0/4**k)**2/(64*A.pi()**2)
        modes.append((arb((a+b)**2),arb((a-b)**2),w,False))
    seq=[C(0) for _ in range(J)]
    for a,b,w,fermion in modes:
        assert w>0 and w<1
        h=1j if a<n else 0
        for i in range(J):
            def fn(x,an):
                z=1-h*(1-x*x)
                t=a+(20-a)*x*x*z
                dt=2*x*(20-a)*(z+h*x*x)
                y=x*((20-a)*z/(t-b)).sqrt(analytic=an)
                v=t if fermion else (t-a)*(t-b)**2/t
                return dt*w*y*v/(t-n)**(i+1)
            k=C.integral(fn,0,1,abs_tol=1e-32,rel_tol=1e-31)
            assert k.is_finite() and k.rad()<A('1e-10'),k
            seq[i]+=k
    seq[0]=C(0,seq[0].imag)
    return seq
R=A('0.0004'); gap=A('.039')
bound=A('1e10')
theta=R/gap
tail=bound*theta**J/(1-theta)
tail1=tail/R*(J+theta/(1-theta))
assert tail<A('1e-17') and tail1<A('1e-12')
def solve(seq,positive,k):
    def f(z):
        v=d=C(0)
        for c in reversed(seq):
            d=v+d*z; v=c+v*z
        for t,w in residues.items():
            if (w>0)==positive:
                v+=k*arb(abs(w))*z/(t-n)/(t-n-z)
                d+=k*arb(abs(w))/(t-n-z)**2
        return v,d
    z=C(0)
    for _ in range(7):
        y,d=f(z)
        z=(z-y/d).mid()
    rad=A('1e-15')
    disk=z+C(A(0,rad),A(0,rad))
    assert abs(disk)<R and disk.imag<0
    y,d=f(z)
    c=d.mid()
    beta=abs(1-f(disk)[1]/c)+tail1/abs(c)
    assert beta<A('0.01') and (abs(y)+tail)/abs(c)+beta*rad<rad
    return -200*(n+disk).sqrt().imag
def log(s,*v):print(s,*[x.str(10) for x in v])
for mu,prior in [(F(1,2),'0.53297884661350'),(F(1,4),'1.53990914019761')]:
    seq=moments(mu)
    def both(k):return [solve(seq,p,k) for p in [False,True]]
    print('mu',mu,'baseline ratios and leading-scale pair')
    log('baseline and leading pair',solve(seq,False,0),*both(A(prior)))
    l,h=0,2*10**9
    while h-l>1:
        b=(l+h)//2
        y=sum(both(A(b)/10**9))
        if y>A('.02'):l=b
        else:h=b
    k=A(l)/10**9
    a,b=both(k)
    assert a>A('.01')>b
    print('retuned numerator divided by 1e9',l)
    log('A and B ratio',a,b)
