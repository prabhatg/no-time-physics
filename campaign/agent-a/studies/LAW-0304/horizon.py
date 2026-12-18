"""Absolute tail bounds and Arb enclosures for r=4, h=1."""
from flint import arb as A,ctx
ctx.prec=128
d=(A(3)/(2*A.pi())).sqrt()/16
b=2/d**2
def vol(x):
    w=x*d
    return b*((1+w).log()-w/(1+w))
def shape(x):
    if x==0:return A(1)
    w=x*d
    return 1+2*w-2*w*(1+w)*(1+1/w).log()
# dx/dv=(1+w)^2/(bdw), w>=12d. Bound 1+w<=exp(1+v/b).
v0=vol(12); a=1-1/b
tail=(1+1/(12*d))*A(1).exp()/(b*d)*(-a*v0).exp()*((3+4*v0)/a+4/a**2)
u=A(0);k=A(0)
N=4096
for i in range(12*N):
    l=A(i)/N;r=A(i+1)/N
    v=vol(l).union(vol(r))
    y=(-v).exp()*(3-4*v)
    u+=y/N
    k+=y*shape(l).union(shape(r))/N
u+=A(0,tail.upper())
k=(k+A(0,tail.upper()))*32*d/A(6).sqrt()
for t in [v0,tail,u,k]:print(t.str(13))
assert u>0 and k<A('.533')
