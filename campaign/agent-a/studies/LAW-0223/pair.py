"""Exact projection and certified witnesses on conformal null diamonds."""
from flint import fmpq_poly as P, fmpq as Q, arb_poly as R, arb as A, acb as C, ctx
from math import comb
ctx.prec=210
X=P([0,1])
def show(*args):
    print(*(a.str(17) if isinstance(a,A) else str(a) for a in args))
def I(p):return p.integral()(1)
def W(h):return P([6*v/((i+2)*(i+3)) for i,v in enumerate(h.coeffs())])
def prob(h):return 6*X*(1-X)*h
def cross(h,k):return I(prob(h)*X**2*W(k))
def J(f):
    z=C.integral(f,0,1,rel_tol=1e-24,abs_tol=1e-26,eval_limit=50000)
    assert z.is_finite() and z.imag.contains(0) and z.real.rad()<1e-17,z
    return z.real
def poly(p,u):
    r=0
    for c in reversed(p.coeffs()):r=r*u+c
    return r
def kernel(s):
    return 2*s.hypgeom_1f1(Q(1,2),Q(3,2))-s.hypgeom_1f1(1,2)
def links(h):
    p=prob(h)
    f=X**2*W(h)
    return J(lambda t,analytic:poly(p,t)*kernel(-100*poly(f,t)))
def projection():
    # Coefficients of P0=u^2+a u+b. Use alternating exponential Taylor
    # expansion integrated over independent x and Z. Remainder via Taylor.
    ctx.prec=350
    def val(k):
        R=A(0); w=A(1)
        for j in range(401):
            z=2*j+5+k
            R+=w*4/((2*j+3)*(2*j+4)*z*(z+1)*(z+2))
            w*=-A(100)/(j+1)
        return R+A(0,abs(w).upper())
    v,w,t=map(val,range(3))
    i,j,k=[A(2)/(z*(z+1)*(z+2)) for z in [5,6,7]]
    a=(v*k-i*t)/(i*w-j*v);b=(-k-j*a)/i
    assert a.rad()<1e-30 and b.rad()<1e-30
    return a,b
def first():
    a,b=projection()
    show('quadratic, linear and constant',1,a,b)
    assert abs(a+A('1.0442993532720073'))<A('1e-13') and abs(b-A('.236020429128338'))<A('1e-13')
    ctx.prec=210
    u=R([0,1])
    for p,e in [('.7','.5'),('.25','.2')]:
        for s in [1,-1]:
            P0=A(p)+s*A(e)*(u*u+a*u+b)
            D=1+u*(1-u)*P0
            H=2*u*u*(1-u)*D
            dens=H.derivative()+2*u
            # Smooth positive real D and density established separately.
            q=J(lambda x,analytic:-poly(P0,x)/poly(D,x))
            amp=(q.exp()**2*(1-2*P0(1)/3)).sqrt().sqrt()
            show('base sign, A, E links, comparable fraction',p,s,amp,100*J(lambda x,analytic:poly(dens,x)*kernel(-100*x*x)),I(dens*u**2)/3)
            for j in [2,3,5,10]:
                show('relative subvolume moment',j,2*I(dens*u**(2*j))/((2*j+1)*(2*j+2)))
def bern(p):
    n=p.degree()
    return min(sum(p[i]*Q(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1))
def both():
    z=4*X*(1-X)
    a=Q(3,100);h=a+(1-a)*Q(5,4)*z
    def lin(k):return cross(h,k)+cross(k,h)
    def kill(k):
        y=z-W(z)(1)
        k=k-W(k)(1)
        return k-y*(lin(k)/lin(y))
    p,q=kill(z*z),kill(z**3)
    j=p/p(0); k=q/q(0)-j
    show('h j k',h,j,k)
    assert j(0)==1 and k(0)==0 and W(j)(1)==W(k)(1)==lin(j)==lin(k)==0
    lo,hi=Q(-388,100),Q(-386,100)
    # All b and s by convexity for h, and Bernstein in x and parameter box
    # using interval subdivision of x and rational projection at extremes.
    for sign in [1,-1]:
        for s in [lo,hi]:
            r=h+sign*a*(j+s*k)
            assert bern(r)>=0 and (r(0)==0 or bern(r)>0)
        def positive(g,r):
            # Polarization. The diagonal at g=r is the unscaled NEC.
            return 5*g.derivative()*r.derivative()-2*(g*r.derivative().derivative()+r*g.derivative().derivative())
        corners=[h+sign*b*(j+s*k) for b in (0,a) for s in [lo,hi]]
        # Each profile is a convex combination. Check all bilinear pairs.
        lower=min(bern(positive(g,r)(X/2)) for g in corners for r in corners)
        show("NEC lower",sign,A(lower))
        assert lower>0
    for b in [Q(2,100),a]:
        signs=[]
        for s in [lo,hi]:
            r,t=h+b*(j+s*k),h-b*(j+s*k)
            assert W(r)(1)==W(t)(1)==1 and cross(r,r)==cross(t,t)
            assert r(1-X)==r and t(1-X)==t
            m,n=links(r),links(t)
            show('b s, link fractions, difference, pair fraction',b,s,m,n,m-n,A(cross(r,r))/3)
            signs.append(m-n)
        assert signs[0]>0 and signs[1]<0
    show('finite b=1/50 amplitude ratio',A(5).sqrt())
if __name__=='__main__':
    first()
    both()
