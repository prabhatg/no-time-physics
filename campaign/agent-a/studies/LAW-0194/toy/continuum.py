"""Enclose roots near B's printed continuum readings using rigorous Arb balls."""
from flint import arb,acb,ctx
ctx.prec=128
pi=arb.pi()
T=arb(8).sqrt()
def B(k,E,P):
    # Integrals over positive half-line. Drop same 1/pi on both sides.
    def integrand(q,flag):
        if k[0]=='a':
            s=(1+(q+P//2)**2).sqrt(analytic=flag)+(1+(q-P//2)**2).sqrt(analytic=flag)
            return 1/(s-E)
        c=q.cos()
        v=c/(4+(P**2-E**2)*c*c)
        if k=='c':return v
        return v*(1+E*c/(4+P**2*c*c).sqrt(analytic=flag))/2
    up={'a1':pi,'a2':10,'b':pi/2,'c':pi/2}[k]
    val=acb.integral(integrand,0,up,rel_tol=1e-20,abs_tol=1e-20)
    assert val.is_finite() and val.imag.contains(0) and val.real.rad()<1e-14
    return val.real
def box(l,r):
    lo=int((l*10**5).floor().unique_fmpz())
    hi=int((r*10**5).ceil().unique_fmpz())
    assert hi-lo<=2 and lo<l*10**5 and r*10**5<hi
    return lo,hi
print("rest100,kind,lower1e8,upper1e8,scoreLo1e5,scoreHi1e5,speedLo1e5,speedHi1e5")
for m,R in [(195,[272995146,272822842,279212539,279329554]),
            (180,[250346884,249439908,268036796,269072481]),
            (150,[212134412,209778760,245187311,250000000]),
            (100,[154767115,150404466,206414974,223606798])]:
    e=arb(m)/100
    target=(e*e+4).sqrt()
    for k,r in zip(('a1','a2','b','c'),R,strict=True):
        l,h=arb(r-1)/10**8,arb(r+1)/10**8
        assert e<l<h<T and B(k,l,2)<B(k,e,0)<B(k,h,2)
        if k=='c':assert l<target<h
        else:assert h<target
        g=box((T-h)/(T-target),(T-l)/(T-target))
        v=box((l*l-e*e).sqrt()/2,(h*h-e*e).sqrt()/2)
        print(m,k,r-1,r+1,*g,*v,sep=',')
