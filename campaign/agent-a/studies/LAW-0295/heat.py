"""Certified heat-kernel integrals for the reduced projection prescription."""
from flint import arb as A,ctx
ctx.prec=208
def out(*args):
    print(*(v.str(14) if isinstance(v,A) else v for v in args))
N=48
nodes=[A.legendre_p_root(N,j,weight=True) for j in range(N)]
mus=list(map(A,('.25','.1','.03','.01','.001','.0001')))
# Dyadic panels to the first power of two beyond 160/mu².
sums=[[A(0),A(0)] for _ in mus]
done=[False]*len(mus)
tad=A(0)
tiny=A(3)**(-2*N)
for i in range(-1,48):
    lo=A(0) if i==-1 else A(2)**i
    hi=A(2)**(i+1)
    mid=(hi+lo)/2; width=(hi-lo)/2
    # Taylor degree 2N-1 in radius 3*width; no division by t.
    # Initial disk Re t >= -1, |t| <=2. Otherwise Re t >= 0.
    scale=A(20).exp() if i==-1 else A(1)
    err=2*(hi-lo)*scale*tiny/(1-A(1)/3)
    tad+=A(0,err)
    for j in range(len(mus)):
        if done[j]: continue
        for k in range(2): sums[j][k]+=A(0,err*4*(mid+3*width)**2)
    for x,w in nodes:
        t=mid+width*x
        a,b,c=[(2*t).bessel_i(j,scaled=True) for j in range(3)]
        weight=w*width
        tad+=weight*a**4
        # U=(I0−I2)/(2 I0), r=I1/I0
        f=weight*t*t*a*a*(3*a*a-a*c-2*b*b)/3
        g=weight*t*t*a*b*(a*c-b*b)*8/15
        for j,mu in enumerate(mus):
            if done[j]:continue
            z=(-t*mu*mu).exp()
            sums[j][0]+=z*f
            sums[j][1]+=z*g
    for j,mu in enumerate(mus):
        if done[j]:continue
        v=hi*mu**2
        if v>160:
            tail=4*(v*v+2*v+2)*(-v).exp()/mu**6
            for k in range(2):sums[j][k]+=A(0,tail)
            done[j]=True
assert all(done)
tad+=A(0,A.pi()**2/(256*hi))
e2=4*A.pi()/137
out('I, induced rho/e², gap in spacing units at leading order',tad,3*tad/4,3*e2*tad/2)
for mu,(f,g) in zip(mus,sums):
    assert f>0 and g<0
    scale=8*A.pi()**2
    out('mu F G difference',mu,f,g,f-g)
    out('finite remainders, tilt',scale*f+2*mu.log()/3,scale*g-4*mu.log()/15,2*e2*(f-g))
r=2*e2*(sums[2][0]-sums[2][1])
assert r>0 and r<1
for j in (2,4):
    f,g=sums[j]
    out('mu, residual after same tilt',mus[j],e2*(f-g)-r/2)
f,g=sums[4]
b=A(1)/6-e2*g
a=A(1)/6-e2*f
d=b-a
c=2*b+a
y=d/(c+(c*c-3*d*d).sqrt())
cut=(y*(d-c*y+d*y*y))**(-A(1)/4)
out('illustrative b a y and P/(m/a_spacing)^0.5',b,a,y,cut)
