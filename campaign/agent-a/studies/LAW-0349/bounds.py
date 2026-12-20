"""Outward ball checks of the curvature twin and spectral tests."""
from flint import arb as R,ctx
ctx.prec=384
def G(x,k):
    return 2*(-(1-k*x).log()-k*x)/k**2
def F(l,x,y,k):
    return G(l,k)+2*l**2*(x-l)*(y-l)/((x*y-l*l)*(1-k*l))
def invert(f,a,b,n):
    assert f(a)<0 and f(b)>0
    for _ in range(n):
        m=(a+b)/2
        v=f(m)
        if v<0:a=m
        elif v>0:b=m
        else:raise ValueError('undecided sign')
    return a.union(b)
def read(t,k):
    A,B,C=t
    x,y=[invert(lambda x:G(x,k)-a,R(0),R(3),165) for a in [A,B]]
    l=invert(lambda l:F(l,x,y,k)-C,R(0),min(float(x),float(y))*R('.999999'),100)
    assert l>0 and l<x and l<y and k*x<1 and k*y<1
    return (x-l)*(y-l)/(l*(1-k*x)*(1-k*y))
D=[[R(z) for z in row.split()] for row in [
   '.01 5.76 .0078073320020915394864511226','2.25 2.25 .8050888174769319319637086594']]
for u,sign in [('.01',1),('.02',-1),('.15',-1),('.18',1),
               ('.014589448741',1),('.014589448743',-1),('.153369014728',-1),('.153369014730',1)]:
    k=R(u)
    a,b=[read(t,k) for t in D]
    assert (a-b)*sign>0 and k*a<1 and k*b<1
    print('K',u,'residual',(a-b).str(14),'d1',((k*a).sqrt().asin()/k.sqrt()).str(12))
# enclose both entire short brackets, not just their endpoints
for a,b in [('.014589448741','.014589448743'),('.153369014728','.153369014730')]:
    k=R(a).union(R(b))
    for A,B,C in D:
        # bracket with outward tests and stop on first overlap
        def enclose(f,hi):
            lo=R(0)
            assert f(lo)<0 and f(hi)>0
            for _ in range(60):
                m=(lo+hi)/2
                if f(m)<0:lo=m
                elif f(m)>0:hi=m
                else:break
            return lo.union(hi)
        x,y=[enclose(lambda z:G(z,k)-v,R(3)) for v in (A,B)]
        l=enclose(lambda z:F(z,x,y,k)-C,R(.99)*min(float(x),float(y)))
        assert l>0 and l<x and l<y and k*x<1 and k*y<1
        q=(x-l)*(y-l)/(l*(1-k*x)*(1-k*y))
        d=(k*q).sqrt().asin()/k.sqrt()
        assert (1<d and d<R('1.05')) if a=='.014589448741' else (R('1.15')<d and d<R('1.23'))
        print('bracket',a,b,'d',d.str(8))
pi=R.pi()
s=R(1);e=R(1);N=4
F1=N*e**2*s/(48*pi**2);F2=N*s**2/(480*pi**2)
for name,value in [('tube min',1/(8*pi**2)),('SJ variance',1/(8*pi**2)),('F1',F1),('F2',F2),
                   ('density continuum',106/(16*pi**2)),('thermal',(-pi/2).exp()),
                   ('isotropic timelike fraction',R(1)/2-1/pi)]:
    assert value>0
    print(name,value.str(14))
assert (10*e**2*F2-s*F1).contains(0)
for p in (4978,4834):print('tetra ratio',(6*R(p)/106**2).str(12))
