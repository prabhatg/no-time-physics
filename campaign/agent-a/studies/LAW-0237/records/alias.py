from sympy import Rational as R, symbols, cancel, factor, solve, simplify
p=R('.0086543123993')
r=1-2*p
c=p/r
v0=R(6,5)
x=c*(v0**3-1)
A=symbols('A')
def state(v):
    t=v-1
    B=cancel((v0**3-1-3*t-3*(1-A)*t**2)/t**3-1+2*A)
    J=1-2*A*t/v+B*(t/v)**2
    D=x/v**2+3*t/v-3*A*(t/v)**2+B*(t/v)**3
    l=3*c
    q=l*v**2*J
    # differentiate x=F*u², D_L=F+g, D_R=x/v²+g, chi constant
    a,b,h=2*x-3-l,-q,4*x
    d,e,k=l/v**2-4*D,q/v**2-2*x/v**3+3*J/v**2+4*D/v,-4*D
    det=a*e-b*d
    du=(h*e-k*b)/det
    dv=(a*k-d*h)/det
    aL=1-du
    aR=cancel(aL/(v*aL+dv))
    C=cancel(-3*du/x)
    Cr=cancel(4+((l*du+q*dv)/x-2*dv/v)/(aL+dv/v))
    return [B,D*v**4/x,C,cancel(aL),aR,Cr,J]
base=[simplify(f.subs(A,0)) for f in state(v0)]
print('F=D',float(x),'base',*[float(f) for f in base])
for v in [R(119,100),R(121,100),R(125,100),R(117,100),R(127,100)]:
    s=state(v)
    for a in solve(s[2]-base[2],A):
        values=[simplify(i.subs(A,a)) for i in s]
        print('v A',float(v),float(a),'B chi C aL aR CR JR',*[float(t) for t in values])
from flint import arb as M,ctx
ctx.prec=164
# Bracket a second epoch at D=x/2 using the two visible and hidden equations.
def predict(a,B,chi,v_target):
    # Instead of assuming rounding, enclose symbolic algebraic numbers with exact rational comparisons.
    def enc(q):
        q0=R(int(q*10**40),10**40)
        assert (q0-R(1,10**40)<q) and (q<q0+R(1,10**40))
        return M(str(q0.p))/M(str(q0.q))+M(0,M('1e-40'))
    a,B,chi,c0,d=map(enc,[a,B,chi,c,x/2])
    def f(t):
        y=t-1
        return 3*y+3*(1-a)*y*y+(1-2*a+B)*y*y*y
    def g(z):return 3*z-3*a*z*z+B*z*z*z
    def j(z):return 1-2*a*z+B*z*z
    def solveUV(u,v):
        e=d-g(1-1/u)
        hub=e*u*u
        return [hub-c0*(f(u)+f(v)),hub/v**2+g(1-1/v)-chi*d*(u/v)**4,e]
    def jac(u,v):
        e=d-g(1-1/u)
        h=e*u*u
        dh=2*u*e-3*j(1-1/u)
        return dh-3*c0*u*u*j(1-1/u),-3*c0*v*v*j(1-1/v),dh/v**2-4*chi*d*u**3/v**4,-2*h/v**3+3*j(1-1/v)/v**2+4*chi*d*u**4/v**5
    def step(u,v,U,V):
        l,m,n,q=jac(U,V)
        X,Y,_=solveUV(u,v)
        det=l*q-m*n
        return u-(q*X-m*Y)/det,v-(l*Y-n*X)/det
    u,v=M(1),M('1.1')
    for _ in range(12):
        u,v=[b.mid() for b in step(u,v,u,v)]
    U,V=u+M(0,M('1e-25')),v+M(0,M('1e-25'))
    un,vn=step(u,v,U,V)
    assert U.contains_interior(un) and V.contains_interior(vn)
    l,m,n,q=jac(U,V)
    X,Y,e=solveUV(U,V)
    assert X.contains(0) and Y.contains(0)
    # D'=-4D, v' and u' with respect to log visible scale
    Z=4*d*U**2
    W=4*d*(U**2/V**2-chi*(U/V)**4)
    du=(q*Z-m*W)/(l*q-m*n)
    dv=(l*W-n*Z)/(l*q-m*n)
    h=1-du/U
    assert e>0 and h>0 and h+dv/V>0
    print('half-load u v F a',*[b.str(14) for b in [U,V,e,h/U]])
    half=d
    joins=[]
    # Use overlapping enclosures for a parametric interval Newton continuation.
    u0,v0=u,v
    for i in range(128):
        fac=M(1)+M(i)/128
        d=half*(fac+M(1)/256)
        for _ in range(5):
            u0,v0=[t.mid() for t in step(u0,v0,u0,v0)]
        d=half*fac.union(fac+M(1)/128)
        U,V=u0+M(0,M('0.00005')),v0+M(0,M('0.002'))
        un,vn=step(u0,v0,U,V)
        assert U.contains_interior(un) and V.contains_interior(vn)
        l,m,n,q=jac(U,V)
        X,Y,E=solveUV(U,V)
        Z=4*d*U**2
        W=4*d*(U**2/V**2-chi*(U/V)**4)
        du=(q*Z-m*W)/(l*q-m*n)
        dv=(l*W-n*Z)/(l*q-m*n)
        h=1-du/U
        assert E>0 and h>0 and h+dv/V>0
        # At a shared endpoint enclose a root inside the intersection.
        d=half*fac
        u1,v1=u0,v0
        for _ in range(5):
            u1,v1=[t.mid() for t in step(u1,v1,u1,v1)]
        U1,V1=u1+M(0,M('1e-20')),v1+M(0,M('1e-20'))
        uu,vv=step(u1,v1,U1,V1)
        assert U1.contains_interior(uu) and V1.contains_interior(vv)
        for l1,l2 in [(U,V)]+joins[-1:]:
            assert l1.contains_interior(U1) and l2.contains_interior(V1)
        joins.append((U,V))
    assert U.contains_interior(M(1)) and V.contains_interior(enc(v_target))
    print('validated continuation boxes',len(joins))
    return e
v=R(121,100)
s=state(v)
a=min(solve(s[2]-base[2],A))
B,chi,C,aL,aR,Cr,J=[simplify(i.subs(A,a)) for i in s]
assert 0<a<1 and B>a*a and chi>base[1]+2 and simplify(C-base[2])==0 and simplify(aL-base[3])==0
assert aR>0 and J>0 and Cr<base[5]-R(3,100)
f0=predict(R(0),R(0),base[1],v0)
f1=predict(a,B,chi,v)
assert not f0.overlaps(f1)
print('F drift fractional difference', (f1/f0-1).str(15))
