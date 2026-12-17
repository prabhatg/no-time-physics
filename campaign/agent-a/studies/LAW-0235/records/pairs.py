from flint import arb as R,ctx
ctx.prec=150
p=R('.0086543123993')
c=p/(1-2*p)
def data(u,v):
    y=[u,v]
    x=c*(u**3+v**3-2)
    t=[x+3*z*(z-1) for z in y]
    J=[6*z-3+2*a/z for z,a in zip(y,t)]
    h=[3*c*z*z/j for z,j in zip(y,J)]
    g=4*sum(a*b for a,b in zip(t,h))/(x*(1+sum(h)))
    w=[1+(x*g-4*a)/(z*j) for z,a,j in zip(y,t,J)]
    assert all(a>0 for a in [x,*t,*J,*w])
    V=w[1]*v**4/(w[0]*u**4)
    C=[2+(2-g)/z for z in w]
    W=w[1]/w[0]
    chi=t[1]*v*v/(t[0]*u*u)
    Y=v/u
    b=chi/(Y*Y)
    assert b>Y and Y>1
    residual=c*(1+Y**3)*u**3+3*(b-Y**2)*u*u/(b-1)-3*(b-Y)*u/(b-1)-2*c
    assert residual.contains(0) and (2-C[0]-W*(2-C[1])).contains(0)
    # Parent pointwise signs in the original (unexpanded Schur) form.
    D=x*(g/2-1)
    L=[3*a/x for a in t]
    K=[3+2*D/z for z in y]
    assert all(a>0 for a in K)
    def positive(a,b,d):
        det=a*d-b*b
        assert a>0 and det>0
        return det
    G=[z*z*a*(3-(4*x-2*D/a)/(3*z))+c*z**4*(4*a-1) for z,a in zip(y,w)]
    positive(G[0],c*u*u*v*v*(2*sum(w)-1),G[1])
    cc=[z*z*(k+2*l)/(4*a)+3*c*z**4/4 for z,k,l,a in zip(y,K,L,w)]
    off=3*c*u*u*v*v/4
    det=positive(cc[0],off,cc[1])
    inv=[cc[1]/det,cc[0]/det]
    cross=-off/det
    bb=[z*l for z,l in zip(y,L)]
    s0=[j*j*i-a*(2*l-3)+3*c*z*z for j,i,a,l,z in zip(bb,inv,w,L,y)]
    s1=[2*(1+a)/z-2*j*i for j,i,a,z in zip(bb,inv,w,y)]
    positive(s0[0],bb[0]*cross*bb[1]+3*c*u*v,s0[1])
    positive(s1[0],-sum(bb)*cross,s1[1])
    return [V,*C,W,chi,W*chi,b-Y]

# Independent map for interval derivatives, with both powers and signs checked above.
from flint import arb_series as S
ctx.cap=2
def map3(u,v):
    x=c*(u**3+v**3-2)
    t=x+3*u*(u-1)
    s=x+3*v*(v-1)
    a=12*u*u-9*u+2*x
    b=12*v*v-9*v+2*x
    l=3*c*u**3
    r=3*c*v**3
    W=((a+l)*(b-4*s)+4*l*t+r*a)/((b+r)*(a-4*t)+4*r*s+l*b)
    return [W*(v/u)**4,W,W*s*v*v/(t*u*u)]

def attempt(A,B,ix):
    a,b=map(R,A)
    exact=data(a,b)
    result=map3(a,b)
    assert all((s-exact[t]).contains(0) for s,t in zip(result,[0,3,5]))
    x,y=map(R,B)
    h=R('1e-9')
    I=x+R(0,h)
    K=y+R(0,h)
    box=data(I,K)
    assert I>R('.5') and I<R('2.5') and K>1 and K<7
    assert a>R('.5') and a<R('2.5') and b>1 and b<7
    assert abs((box[1]-box[2])-(exact[1]-exact[2]))>R('.1')
    def jac(A,B):
        p=map3(S([A,1]),S([B]))
        q=map3(S([A]),S([B,1]))
        return [[p[i][1],q[i][1]] for i in ix]
    (j,k),(l,m)=jac(x,y)
    det=j*m-k*l
    assert not det.contains(0)
    d=[[m/det,-k/det],[-l/det,j/det]]
    d=[[e.mid() for e in row] for row in d]
    assert not (d[0][0]*d[1][1]-d[0][1]*d[1][0]).contains(0)
    f=[map3(x,y)[i]-result[i] for i in ix]
    # T(z)=z−d(F(z)−F_target). Use mean value expansion around center.
    dr=jac(I,K)
    for i in range(2):
        err=abs(sum(d[i][k]*f[k] for k in range(2)))
        eta=sum(abs(int(i==j)-sum(d[i][k]*dr[k][j] for k in range(2))) for j in range(2))
        assert err+eta*h<h
    print('pair',''.join('VWJ'[i] for i in ix))
    for pt,t in [(A,exact),(B,box)]:
        print('u v V W J C_L C_R difference',*pt,*[format(float(r),'.9g') for r in [t[0],t[3],t[5],t[1],t[2],t[1]-t[2]]])
attempt(['.61','4.36'],['.69100417534186853','4.2076104622960493'],[0,2])
attempt(['1.39','5.58'],['1.0662337373300765','3.223853355788441'],[1,2])
# Exact Bernstein certificate for V,W.
import sympy as s
from fractions import Fraction
from math import comb
U,V=s.symbols('u v')
p0=s.Rational('0.0086543123993')
c0=p0/(1-2*p0)
def certify(expr):
    # substitute U=1/2+2z, V=1+6w on the unit square, convert from power basis
    poly=s.Poly(expr.subs({U:s.Rational(1,2)+2*U,V:1+6*V}),U,V)
    m,n=poly.degree_list()
    terms=[(a,b,Fraction(int(v.p),int(v.q))) for (a,b),v in poly.terms()]
    def val(i,j):
        return sum(r*comb(i,a)*comb(j,b)/(comb(m,a)*comb(n,b)) for a,b,r in terms if a<=i and b<=j)
    low=min(val(i,j) for i in range(m+1) for j in range(n+1))
    assert low>0
    print('Bernstein degree and min coefficient',m,n,format(float(low),'.12g'))

def formula(u,v):
    x=c0*(u**3+v**3-2)
    t=x+3*u*(u-1)
    a=12*u**2-9*u+2*x
    b=12*v**2-9*v+2*x
    return (b+3*c0*v**3)*(a-4*t)+12*c0*v**3*(x+3*v*(v-1))+3*c0*u**3*b
den,num=formula(U,V),formula(V,U)
def scale(P):return U*P.diff(U)+V*P.diff(V)
der=s.cancel((scale(num)*den-num*scale(den))/(V-U))
certify(den)
certify(der)
# The same proof cannot extend indefinitely.
for a in [3,4]:
    val=der.subs({U:a,V:2*a})
    print('derivative sign at u,v',a,2*a,s.sign(val))
    assert s.sign(val)==(1 if a==3 else -1)
