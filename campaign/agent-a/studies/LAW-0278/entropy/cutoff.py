"""Positive interval sums for the first-light control."""
from flint import arb as A,ctx
ctx.prec=108
third=A(1)/3
edge=A(2).log()/2
def f(x):
    z=(-2*x).exp()
    return z.min(1-z).beta_lower(third,third,regularized=True)**3
def integ(a,b,n):
    h=(b-a)/n
    m=z=A(0)
    prev=f(a)
    for i in range(n):
        l=a+i*h
        nxt=f(l+h)
        area=prev.union(nxt)*h
        z+=area
        m+=area*l.union(l+h)**2
        prev=nxt
    return z,m
z,m=integ(A(0),edge,8192)
limit=A(15)
x,y=integ(edge,limit,65536)
# F <=216 exp(-2u), hence tail bounds for its zeroth and second moments.
t=108*(-2*limit).exp()
z+=x+A(0).union(t)
m+=y+A(0).union(t*(limit**2+limit+A(1)/2))
u2=m/z
def bounds(v,scale=100):
    lo=int((scale*v.lower()).floor().unique_fmpz())
    hi=int((scale*v.upper()).ceil().unique_fmpz())
    return lo/scale,hi/scale
print('mean u^2',*bounds(u2,100000))
print('first light (Gyr) mean L bounds')
last=A(10000)
for time in ['.1','.2','.5']:
    d=A(time)*2/3
    mean=u2*d.expint(1)*d.exp()/((1+d)*(A(9)/104)**2)
    assert mean<last and mean.rad()<mean/500
    print(time,*bounds(mean))
    last=mean
