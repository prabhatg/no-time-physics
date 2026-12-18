"""160-bit enclosures for the scattering and kinetic cost tests."""
from flint import ctx,arb
ctx.prec=160
def fmt(*xs):return ' '.join(x.str(12) for x in xs)
def close(x,y):
    assert (x-y).contains(0) and abs(x-y)<arb("1e-32")
def energy(u):
    return (1+(2*u.sin())**2+(2*(u/2).sin())**2).sqrt(),(1+(2*(u/2).sin())**2).sqrt()
def improved(u):
    s=2*(u/2).sin()
    return (s+s**3/24)*(1+s*s/8)*(u/2).cos()
def rod(u,w):
    D=(9+w*u**4).sqrt()
    e=(1+(5 if w==17 else 1)*u*u+(3-D)/2).sqrt()
    return D,e,(1+3/D)/2
for L in [8,12,16,24,32,48,64]:
    u=2*arb.pi()/L
    V=L**3
    e,f=energy(u)
    lat=2*u.sin()-(2*u).sin()
    close(lat,2*u.sin()*(1-u.cos()))
    imp=2*improved(u)-improved(2*u)
    v=1/(4*V*e*f)
    d1,e1,z1=rod(u,17)
    d2,e2,z2=rod(u,1)
    dx=u**3*(7/d1-1/d2)/2
    close(dx,(u-u**3/(2*d1))+(u-u**3/(2*d2))-(2*u-8*u**3/(2*d1)))
    vrod=z1*z2/(4*V*e1*e2)
    # F²=1. λ=1 here only for displaying relative scales in the two-state truncation.
    cost=dx**2/V
    for test in (lat,imp,v,dx,cost,vrod):assert test>0
    print(L,'nearest improved rod',fmt(lat,imp,dx))
    print(L,'scaled /u³ /u⁵ /u³',fmt(lat/u**3,imp/u**5,dx/u**3))
    print(L,'Vfi, abs comm, Vrod, cost, Vrod/cost',fmt(v,lat*v,vrod,cost,vrod/cost))
    print(L,'boost ratio for u and 2u',fmt(u.sin()/u,(2*u).sin()/(2*u)))
print('vmax',fmt((arb(3)/2).sqrt()))
print('log force separation and SNR sigma=0.1 each',fmt((arb(3)/2).log(),(arb(3)/2).log()*10/arb(2).sqrt()))
