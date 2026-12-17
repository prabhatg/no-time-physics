"""LAW-0263 independent internal preparation tests, GeV units."""
from flint import arb as A, acb, ctx
from math import exp
from scipy.integrate import solve_ivp
ctx.prec=160
P=A.pi()
def show(*args):
    print(*(f"{float(a):.9g}" if not isinstance(a,str) else a for a in args))
def beta(n):return 11-A(2)*n/3
def run(mu,spec):
    ia=1/A('.118')
    last=A('91.19')
    n=5
    for split,add in spec:
        if mu<=split:break
        ia+=beta(n)*(A(split)/last).log()/(2*P)
        last=A(split)
        n+=add
    return 1/(ia+beta(n)*(mu/last).log()/(2*P)),n
def trace(alpha,n):
    a=1+5*A(n)/12
    b=1+A(n)/6
    lo=a*beta(n)*alpha**2/3
    ratio=6*(4*P*alpha*b**3).sqrt()/(P*a)
    return lo,ratio,lo*(1-ratio)
print('T mu/T nf alpha LO abs5/4 LO+plasmon')
for spec in [[(173,1)],[(173,1),(45000,3),(37123000,1)]]:
    for t in [5,500,2500,60000,200000,1500000]:
        for k in [1,2,4]:
            alpha,n=run(k*P*t,spec)
            show(t,k,n,alpha,*trace(alpha,n))
    # Entire rectangle covered by independent monotonic coupling extrema and active set.
    amin=run(4*P*1500000,spec)[0]
    amax=run(P*5,spec)[0]
    for n in ([5,6] if len(spec)==1 else [5,6,9]):
        lo,ratio,nlo=trace(amin,n)
        hi,_,bottom=trace(amax,n)
        show('envelope nf LOmin LOmax ratioMin NLOmin NLOmax',n,lo,hi,ratio,bottom,nlo)
        assert lo>A('.013') and ratio>A('1.13') and nlo<0
print('EW crossover total SM T c_low c_high')
for t,c,e in [(140.010128,'.704487','.005745'),(159.981303,'.689387','.007766'),(170.018980,'.581949','.008432')]:
    show(t,A(c)-A(e),A(c)+A(e))
print('SM total stress T c_low c_high')
for t,w,dw,g,dg in [(500.51831,'.33309133','.00065014694','104.14830','2.1930672'),(2503.8882,'.33322337','.00035418626','104.21228','1.3695917'),(10004.491,'.33324028','.00022346209','104.27570','.96200528')]:
    lo,hi=[P**2/30*(A(g)+A(dg))*(1-3*(A(w)+i*A(dw))) for i in [1,-1]]
    assert lo<0<hi
    show(t,lo,hi)
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
eps=f/(A(6).sqrt()*M)
m0=A('.0755')**2/f
dm=A('.44e-9')
def action(k):
    z=acb(k)
    return 8/P*(z.elliptic_e()-(1-z)*z.elliptic_k()).real
def scores(t,c,s,r):
    t=A(t)
    c,s,r=map(A,[c,s,r])
    ma=(eps*c).sqrt()*t**2/f
    C=m0*f*f*ma/(s*t**3*dm)
    Y=dm/m0
    rot=Y*s*t**3/f**2
    show('T Fhalf F0.9 Fsep torque/rho rot/rho rot/(2m)',t,C*action(A('.5')),C*action(A('.9')),C*8/P,eps*c/r,rot**2*f*f/(2*r*t**4),rot/(2*ma))
    return C
C=scores(2500,'.01131290469','45.99004508','34.49536204')
assert C*action(A('.9'))>A('.00039') and C*8/P<A('.000487')
late=scores(4,'.68294346','34.47660796','26.02819183')
assert late*action(A('.5'))>1
assert late*action(A('.3'))<1
scores(5,'.56936242','34.92060532','26.33279459')
print('conditional no-rotation bound T LO c upper Fsep upper')
for t in [2500,60000,200000,1500000]:
    a=run(P*t,[(173,1)])[0]
    c=trace(a,6)[0]
    upper=m0*f*(eps*c).sqrt()*8/(P*45*t*dm)
    show(t,c,upper)
print('ramp p visibleS(3H)/Sf x xprime/R actionRatio ODE-max-error')
R=A(800)
def basis(p,N):
    nu=1/(2*p)
    y=R*(p*N).exp()/p
    b=(1+nu).gamma()*(2/y)**nu
    return b*y.bessel_j(nu),-b*y.bessel_j(nu+1)*(p*N).exp()
for power in [1,2,10,100,1000,10000]:
    p=A(power)
    x,v=basis(p,0)
    u=-12/p
    start=basis(p,u)
    def rhs(N,y):
        return 800*y[1],-y[1]-800*exp(2*power*N)*y[0]
    sol=solve_ivp(rhs,[float(u),0],list(map(float,start)),method='DOP853',rtol=2e-12,atol=2e-14)
    assert sol.success
    err=max(abs(float(x)-sol.y[0,-1]),abs(float(v)-sol.y[1,-1]))
    assert err<1e-7
    j=x*x+v*v
    show(p,(3/R)**A('1.5'),x,v,j,err)
    if power==2:assert j<A('.00010')
    if power==10000:assert j>A('.97')
# Degenerate cold/hot endpoint with a single hot yield and equal entropy factors.
x=A('.01')
show('same normalized cold yield X=amplitude, T1 X1 T2 X2 X1^2/T1 X2^2/T2',2500,x,10000,2*x,x*x/2500,4*x*x/10000)
