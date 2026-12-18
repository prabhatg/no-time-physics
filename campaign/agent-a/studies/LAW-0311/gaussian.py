"""Interval quadrature in x=s(t-b). Report e^(b s) s^(5/2) times negative signal."""
from spectrum import A,C,pi,P,U,c,ctx,tail
ctx.prec=148
def H(t):
    y=A(0)
    for b,d in reversed(P[1]):y=-t*y+d
    return y
lo=A('1.510');hi=A('1.511')
for i in range(95):
    m=(lo+hi)/2
    if H(m)>tail:hi=m
    elif H(m)<-tail:lo=m
    else:raise ArithmeticError
b=lo.union(hi)
err=sum((abs(v)+5*abs(w))*A(3)**j for j,(v,w) in enumerate(P[1]) if j>=24)+tail
assert err<A('1e-25') and b.rad()<A('1e-29')
def lip(t,analytic):
    l=t.log(analytic=analytic);a=C(0);h=C(0)
    for v,w in reversed(P[1][:24]):
        a=-t*a+v;h=-t*h+w
    a+=h*l-1/t
    d=1+U*(a+C(0,pi)*h)/16
    f=1+U*(a-C(0,pi)*h)/16
    return h+16*c*(d.log(analytic=analytic)-f.log(analytic=analytic))/C(0,2*pi)
# Remainder of the alternating Taylor polynomial bounded by the next
# integrated moment, even for arguments bigger than one.
moms=[(A(3)/2).gamma()]
for j in range(10):
    moms.append(-moms[-1]*(2*j+1)*(2*j+3)/(4*(j+1)))
values=[]
for L in [8,12,16,24,32,48,64]:
    s=A(L)**2
    def fn(x,analytic):
        t=b+x/s
        f=C(0)
        for v in reversed(moms[:-1]):f=f/(2*s*t)+v
        return lip(t,analytic)*(-x).exp()*f*s/(2*t).sqrt(analytic=analytic)
    a=C.integral(fn,0,45,abs_tol=1e-13,rel_tol=1e-13,eval_limit=50000).real
    pad=6*46*(-A(45)).exp()+6*abs(moms[-1])/(2*s*b)**10+3*s*err
    z=a+A(0,pad.upper())
    assert z>A('.004') and z<6 and z.rad()<A('1e-8')
    print('Gaussian',L,z.str(13),(z*(-b*s).exp()/L**5).str(11))
    values.append((A(L).log(),z.log()-5*A(L).log()))
n=len(values)
x=sum(v for v,w in values)/n;y=sum(w for v,w in values)/n
p=-sum((v-x)*(w-y) for v,w in values)/sum((v-x)**2 for v,w in values)
print('residual C,p',(y+p*x).exp().str(11),p.str(11))
