"""Untagged lens calibration. All time outputs are normalized to a flat panel."""
from flint import arb as A, fmpq as Q, ctx
import sympy as S
ctx.prec=230
def report(*args):
    print(*(f'{float(x):.10g}' if isinstance(x,A) else str(x) for x in args))
def cubic(r,b,c):
    x=(r-b).sqrt(); y=(r-c).sqrt()
    return r**3-r-2*(x*y/(x+y))**2
def inverse(b,c):
    # bracket for the synthetic test cells excluding the null
    left=A(1);right=A(2)
    assert b<1 and c<1 and cubic(left,b,c)<0 and cubic(right,b,c)>0
    for _ in range(120):
        mid=(left+right)/2
        v=cubic(mid,b,c)
        if v<0:left=mid
        else:
            assert v>0
            right=mid
    r=left.union(right)
    x=(r-b).sqrt();y=(r-c).sqrt()
    return r,y/(x+y),x*y/r
def optical(a,u):
    g=4*a*(1-a)*(1+u)
    out=g
    # 4J along each wing parametrized inward from its tip
    for t in [a,1-a]:
        if g<2*t:
            m=4*t*t/(4*t-g)
            assert m>g
            out=m
    return g.sqrt(),out.sqrt()
def algebra():
    x,y,r,s,b,c=S.symbols('x y r s b c',positive=True)
    # Cubic identity for the impulse and curvature-independent m.g.f. term
    H=3*s**2-2*b*s**3
    assert S.simplify(S.diff(-6*s*s*S.log(s)+2*b*s**3,s,3)+2*H.diff(s)/s**2)==0
    x2,y2=S.symbols('A B',positive=True)
    L=x2*y2/(S.sqrt(x2)+S.sqrt(y2))**2
    assert S.simplify(L.diff(x2)-(S.sqrt(y2)/(S.sqrt(x2)+S.sqrt(y2)))**3)==0
    a=y/(x+y);u=x*y/r
    assert S.simplify(2*a*(1-a)*u-2*(x*y/(x+y))**2/r)==0
    # Entire CDF inversion of the pulse profile from the lower volume F
    J,g=S.symbols('J g',positive=True)
    dx=x*(1-x)/J
    density=g*J/(6*x**2*(1-x)**2)
    assert S.cancel(density*dx**2-g/(6*J))==0
    print('shape, cubic derivative and inverse algebra passed')
def impulse():
    print('alpha u b_f b_r enhancement Dshock/T Dmax/T recovered alpha u')
    for a in [A(1)/3,A(1)/2,A(2)/3,A(2)/5]:
        for u in [A(1)/4,A(1)/2,A(3)/2]:
            r=(1+2*a*(1-a)*u).sqrt()
            b=r*(1-u*(1-a)/a);c=r*(1-u*a/(1-a))
            # The outer coefficient can exceed 1 in general. For this grid it does not.
            assert min(a,1-a)/r>A('.24')
            ri,ai,ui=inverse(b,c)
            for i,j in [(ri,r),(ai,a),(ui,u)]:assert abs(i-j)<A('1e-30')
            D,Dmax=optical(a,u)
            report(a,u,b,c,r*r,D,Dmax,ai,ui)
knots=[Q(3,50),Q(9,50),Q(6,25)]
def coefficient(i):
    z=Q(1)
    for j in [Q(0)]+knots:
        if j!=i:z*=i-j
    return 1/(2*z)
for k in (1,2,3):assert sum(coefficient(j)*j**k for j in knots)==(Q(1,2) if k==3 else 0)
def extract(survival,scale=Q(1)):
    return sum(A(coefficient(x)/scale**3)*(survival(x*scale)-1+6*A(x*scale)**2*A(x*scale).log()) for x in knots)
def observed(hist,scale=Q(1)):
    """hist[j] counts points with j predecessors (or successors), inner points only."""
    n=sum(hist)
    assert n>1 and len(hist)<=n and min(hist)>=0
    def survival(s):
        return A(sum(count for j,count in enumerate(hist) if j>(n-1)*s*s))/n
    return extract(survival,scale)
def controls():
    # No ties. A total order of 101 events has predecessor counts 0,...,100.
    for scale in [Q(1),Q(4,5)]:
        trial=observed([1]*101,scale)
        target=extract(lambda s:A(100-int(100*s*s))/101,scale)
        assert abs(trial-target)<A('1e-35')
        for b in [A('-.75'),A('.55'),A('.9')]:
            def survival(z):
                s=A(z)
                return 1-6*s+s*s*(1-6*s.log())+2*b*s**3
            assert abs(extract(survival,scale)-b)<A('1e-35')
    print('histogram indexing and cubic coefficient recovery passed')
def coverage():
    print('knots and weights',[(str(i),str(coefficient(i))) for i in knots])
    print('log10 lambda  event_r fraction_r b_r  alpha_error T_error Dshock_error Dmax_error  1%_passes_alpha_T_Dshock_Dmax')
    for power in range(6,22,3):
        n=A(10**power);m=n/2
        delta=((A(400)*m).log()/(m-1)).sqrt()
        eps=(A(2400).log()/(2*m)).sqrt()
        ratios=(3*A(160).log()/n).sqrt()
        assert ratios<A('.5') and delta<A(knots[0])
        radius=sum(A(abs(coefficient(i)))*(eps+delta/(2*(A(i)-delta))) for i in knots)
        gamma=2*radius
        alpha=5*gamma/3
        # Reciprocal age ratios bounded on the parameter box.
        T=((1+ratios)/(1-ratios)).sqrt().sqrt()*(1+gamma/2).sqrt()
        diag=4*alpha/3+2*A('1.75').sqrt()*gamma
        shape=T*(1+9*diag/10).sqrt()
        errs=[alpha,T-1,shape-1,shape-1]
        report(power,delta,eps,radius,*errs,*(e<A('.01') for e in errs))
def finite():
    print('box width strength b Xwing enhancement Dmax/T fitted u Tfit/T Dfit/D')
    for length in ['.01','.1','.25']:
        for strength in [1,2]:
            w=A(length);k=(A(strength)/w).sqrt()
            a=(1-w)/2
            D=2*a*(k*w).cos()+(1/k-a*a*k)*(k*w).sin()
            m=(k*w).cos()-a*k*(k*w).sin()
            assert D>0
            B=m/D
            # Left Jacobi field f, right field f(1-x).
            f=lambda z:a*(k*z).cos()+(k*z).sin()/k
            J=f(w/2)**2/D
            # Product-to-sum integrals on the constant-density portion.
            wing=a*a/2-B*a**3/3
            core=((a*a+1/k**2)*(k*w).sin()/k+(a*a-1/k**2)*w*(k*w).cos())/2+a*w*(k*w).sin()/k
            W=6*(2*wing+core/D)
            r=W.sqrt()
            b=B*r
            ri,ai,ui=inverse(b,b)
            assert a/r>A('.24')
            assert abs(ai-A('.5'))<A('1e-29')
            assert 1-2*B*a>0 and k*w<A.pi()/2
            # Central maximum on the full diamond; compare K reconstruction.
            T=(r/ri).sqrt()
            Diam=T*(1+ui).sqrt()/(2*J.sqrt())
            report(w,strength,b,a/r,W,2*J.sqrt(),ui,T,Diam)
def trap():
    print('weak unmarked pulses. location, Dshock/Tflat, Dmax/Tflat')
    v=A('1e-13')
    for z in [A(1)/3,A(1)/2]:
        L=z+(1-z)/(1+v*(1-z))
        a=z/L
        u=v*L*a*(1-a)/(1-v*L*a*(1-a))
        D,M=optical(a,u)
        report(a,D*L.sqrt(),M*L.sqrt())
    report('TV bound',2*v*A(10**21).sqrt())
if __name__=='__main__':
    algebra();controls();impulse();coverage();finite();trap()
