"""Interval integration of the post-radial continuum angular integral at finite R."""
from flint import acb as B,arb as A,ctx
ctx.prec=100
q=A(1)/8
def shift(p,R):
    e=(1+p*p).sqrt()
    R=A(R)
    # Pair the directions analytically before integration where cancellation matters.
    def f(z,flag):
        x=p*z
        u2=e*e-x*x
        y=R-x
        l=(u2+y*y).sqrt(analytic=flag)
        c=1+u2/2-x*x
        k=l+y
        return c*k.log(analytic=flag) - 2*x*(l-R) - x/k+u2*u2/(4*k*k) - c*u2.log(analytic=flag)/2 + x*x/u2-(e*e+x*x)/4
    v=B.integral(f,-1,1)
    assert v.imag.contains(0)
    l=(1+R*R).sqrt()
    rest=3*(l+R).log()/2+1/(4*(l+R)**2)-A(1)/4
    return q/(2*A.pi()**2*e)*(v.real/2-rest)
def ticks(x):return int((x*10**10).floor().unique_fmpz())
for R in (1,2,3,16,256,2**16):
    shifts=[shift(A(P)/2,R) for P in (1,2,3)]
    z=-shifts[1]*A(2).sqrt()/2
    for P,w in enumerate(shifts,1):
        p=A(P)/2
        e=(1+p*p).sqrt()
        gap=2*e-((A(199)/100)**2+P**2).sqrt()
        v=(w+2*z*p*p/e)/gap
        if R==2**16:assert abs(w-q*p*p/(12*A.pi()**2*e))<A(1)/10**10
        print(R,P,ticks(w),ticks(w/gap),ticks(v) if P!=2 else 0)
