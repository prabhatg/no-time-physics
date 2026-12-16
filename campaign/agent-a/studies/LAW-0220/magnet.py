from rows import rows,B,P
from flint import arb as A, ctx, arb_poly as Poly, arb_series as Series
from math import factorial as fac
import z3 as z
ctx.prec=480
def show(name,*v):
    print(name,*[e.str(14) if isinstance(e,A) else e for e in v])

def moments(n):
    M=[P/(k+1) for k in range(n+1)]
    for a,U,y,H,j,h in rows:
        C=2*H
        D=2*(H-y)
        assert h==0 and 0<a<U<1
        for k in range(n+1):
            M[k]+=j*(U**(k+1)*y**3-3*a*D/2)/(k+1)
            D=(U**(k+1)*y-a*C/2)/(k+1)
            C=D+a*C
    return [w/B for w in M]
N=168
R=28
M=moments(R+4)
assert M[0].contains(1) and M[2]<1
show('M2 through M5',*M[2:6])
ctx.cap=N+4
# x=b s. Taylor coefficients, using cancellations at x=0 before division.
S=Series([A(1)/fac(i+1) if i%2==0 else 0 for i in range(N+4)])
U=Series([A(1)/fac(i) if i%2==0 else 0 for i in range(N+4)])
h=1/S
g=Series([(S[i+1]-U[i+1]) for i in range(N+3)])*h
assert g[1].contains(-A(1)/3) or g[1].overlaps(-A(1)/3)
# First three scalar heat coefficients for b>0 follow from the same series.
assert h[2].overlaps(-A(1)/6)
# Radius 2 majorants for the series of absolute coefficients
inv=1/(2-A(2).sinh()/2)
der=(A(2).cosh()-A(2).sinh()/2)*inv/2
assert 0<inv<6 and 0<der<6
show('weighted norm cap reciprocal, reduced coth',inv,der)
amax=A('1.0201')
zmax=amax/10000
def heat(b):
    b=A(b)
    Y=b*amax/8
    m=2/b
    w=zmax*b*der/4
    assert Y<N
    amp=M[2]*b/2*inv*(m+w).exp()
    rem1=amp*Y**N/fac(N)/(1-Y/(N+1))
    rem2=amp*Y.exp()*(m**R+w**R)/fac(R)
    show('b, series error, mass and transverse truncation error',b,rem1,rem2)
    assert rem1+rem2<A('1e-14')
    a=[A(0)]*(N+1)
    for i in range(1,N+1):
        a[i]=-b*(b/4)**(i-1)/fac(i-1)
    p=[Poly([]) for _ in range(R)]
    H=h
    for j in range(R):
        val=Poly([])
        for k in range(R):
            # Recenter in sigma before applying the interval-valued spectral moments.
            q=Poly([a[i]*H[i-k] if i>=k else 0 for i in range(1,N+1)])
            val+=q(Poly([1,1]))*(M[k+2]*(-1/b)**k/fac(k))
        p[j]=val*((b/4)**j/fac(j))
        H=H*g
    err=A(0,(rem1+rem2).upper())
    def evaluate(delta,z):
        r=A(0)
        for c in reversed(p):
            r=r*z+c(delta)
        return r+err
    return evaluate
def base(s):
    r=sum(M[i+3]*(-s/4)**i/(fac(i)*fac(i+1)) for i in range(R))
    return r+A(0,'1e-50')
lo,hi=A('.9801'),A('1.0201')
out={}
for b in [20,40,240]:
    f=heat(b)
    core=f(A(0),A(0))
    D=core/base(A(1))-1
    show('b, G at center, D at center',b,core,D)
    box=None
    for j in range(256):
        s=(lo+(hi-lo)*j/256).union(lo+(hi-lo)*(j+1)/256)
        d=f(s-1,A(0).union(zmax))/base(s)-1
        box=d if box is None else box.union(d)
    out[b]=box
    show('b and finite aperture D lower and upper',b,box.lower(),box.upper())
contrast=out[40]-out[240]/36
show('normalized contrast range',contrast.lower(),contrast.upper())
assert out[40] < -14 and contrast < -14
# Interpolate a free additive field-squared plus field-fourth response at b=40,240.
w=A(1)/4
u=w*(36-w)/35
v=w*(w-1)/(36*35)
hold=out[20]-u*out[40]-v*out[240]
show('b20 extra contrast lower/upper',hold.lower(),hold.upper())
# Full Wilson two-step compressed losses at most two.
assert out[40].upper() < -2
# Resolved upper bound on absolute modulation from all terms.
W=2*(M[3]+M[4]*amax/8+M[5]*amax**2/192/(1-amax/48))/(M[3]-M[4]*amax/8)
show('resolved Wilson universal |D| cap',W)
assert W<3
# Sign of first actual Duhamel two-leg term at endpoint rest, G in -1/(8π) units.
for b in [40,240]:
    d=(M[3]+M[2]*b*b/24)/base(A(1))-1
    show('corrected two legs D at rest unit chord',b,d)
# All-mode envelope of the Gaussian control.
gcap=11*A(21).log()/20+11*(-A(1)).exp()/21+A(1)/24
show('Gaussian DW upper cap',gcap)
assert gcap<2
# Finite powers and repair residual at the old apertures, conservative enough for all intermediate chords.
def budget(b,L,sigma):
    a=A(b)**2/12
    p=1+a*L**2
    e=4*a*(1+a*L**4/4)
    r=sigma/4
    j=1
    while True:
        f=e**j*(r**(2*j-1)/(fac(2*j-1)*fac(2*j))+p*r**(2*j)/(fac(2*j)*fac(2*j+1)))
        q=e*r*r/((2*j)*(2*j+1)**2*(2*j+2))
        if q<1 and f*M[2]/(1-q)<A('.00001'): break
        j+=1
        assert j<500
    show('b, lab T cap, omit j and later, absolute remainder in 8pi units',b,L,j,f*M[2]/(1-q))
for b in [0,1,40,240]: budget(b,A('1.02'),amax)
# Small A panel z<=A. Direct corrected two-leg error dominated by all terms from three legs on.
for b in [1,40,240]:
    a=A(b)**2/12
    for j in range(1,81):
        s=A(2)**(-j)
        # in a diamond of lab duration <= sqrt(2s), edge transverse z <= 2s
        U=1+6*a*s
        ratio=U*s/24
        if ratio<1 and M[2]*U**2*s/8/(1-ratio)<M[3]/100:
            show('corrected two-leg sufficient A<=2^-j, error/M3',b,j,M[2]*U**2*s/8/(1-ratio)/M[3])
            break
    assert j<64
for b in [40,240]:
    for q in [24,32]:
        x=A(q)/b
        i=-x.exp()*(-x).ei()
        p=i/b
        r=(2-(1+2*x)*i)/b
        show('Q, b, bare residual ratios at t=0, lowest and excited',q,b,1-(q+b)*p,1-(q+3*b)*r)
        if b==240:
            assert (q+b)*p>2 and r<0
def reject(tag,*c):
    s=z.Solver()
    s.add(*c)
    a=s.check()
    print(tag,a)
    assert a==z.unsat
d,r,s=z.Reals('d r s')
reject('all-mode correction',d>=1,d<=4,z.Or(1-2*d/5>z.Q(3,5),1-2*d/5<z.Q(-3,5)))
reject('Gaussian damped',d>=z.Q(1,2),d<=2,z.Or(1-4*d/5>z.Q(3,5),1-4*d/5<z.Q(-3,5)))
reject('contact fit vs two-field contrast',d<=-14,r>=-4,s>=0,d+z.Q(2,1000)>=r-z.Q(2,1000))
assert (A(3)/5)**10 < A('.00605')
assert hold>17 and out[20]>13
# Independent characteristic coefficient recurrence. At z=0 use no hyperbolic functions.
# Evaluate mass polynomial at the centers after summing in sigma.
for b in [20,40,240]:
    a=A(b)**2/12
    mass=Poly([0,1])
    f=[mass,Poly([a])]
    total=f[0]
    for i in range(N-1):
        nxt=[]
        for j in range(min(i+3,N-i-1)):
            get=lambda k:f[k] if 0<=k<len(f) else Poly([])
            nxt.append((4*(j+1)**2*get(j+1)-mass*get(j)-3*a*get(j-1))*
                (A(1)/(4*(i+1)*(i+2+2*j))))
        f=nxt
        total+=f[0]
    # Terms beyond mass degree R−1 bounded by heat majorant above.
    center=sum(total[k]*M[k+2] for k in range(R))
    show('direct wave recurrence, b and center G without remainder',b,center)
    assert center.overlaps(heat(b)(A(0),A(0)))
