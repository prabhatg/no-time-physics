"""Variation bound on the linear problem. Decimal inputs as printed."""
import csv
import z3
from flint import arb as A,ctx
ctx.prec=320
e=A('34.50342350519143')
m=A('.00543157422')
b=(3*A('2.435e27')**2*m*m/(4*e*170**4*A('1e36'))).sqrt()
a=b*(A(170)/10000)**2
c=A(5)/8
q=A(1)/4
def Q(x):return 1+3/(16*x*x)
Y,V=A('9.34352946794e-7'),A('-3.65332766e-9')
width=A('2.739456e-9')
one=A(0,1)
def target():
    y,v=Y+width*one,V+width*one
    h=A('.5869782958233656')/(4*e*b**(5*q)*Q(b))
    R=((b**(3*q)*y-h)**2+b**(6*q)*(v+3*y/(4*b))**2/Q(b))
    # Upper bound even when a component interval crosses zero
    return R.upper().sqrt().upper()
def early(f):
    n=(c/a).log()/2
    eta=(-n).exp()
    return f/e*((3*q-11*c*c/20)*(n-1+eta)+(1-eta)/2)/(c**q*Q(c).sqrt())

targetBound=target()
print('targetUpper',float(targetBound))
assert targetBound < A('3e-7')
with open('../curve.csv') as src:
    rows=[list(map(A,r)) for r in list(csv.reader(src))[1:]]
def bound(i,n):
    L=(b/c).log()/2
    H=(A(1000)/17).log()
    tv=A(0)
    low=A(1)
    slope=A(10)
    for j,(l,r) in enumerate(zip(rows,rows[1:])):
        assert l[0]==A(j)/32 and r[0]==A(j+1)/32
        D,C=l[i:i+2]
        d,u=r[i:i+2]
        B=(3*(d-D)*32-2*C-u)*32
        M=(2*(D-d)*32+C+u)*32**2
        for k in range(n):
            left=A(j)/32+A(k)/(32*n)
            if left>H:break
            w=A(1)/(32*n)
            off=A(k)/(32*n)+w/2+one*w/2
            f=D+off*(C+off*(B+off*M))
            df=C+off*(2*B+3*off*M)
            assert f>0
            slope=slope.min((4+df/f).lower())
            if not left+w < L: low=low.min(f.lower())
            if not left>L:
                x=b*(-2*(l[0]+off)).exp()
                dh=(df+f*(10*q-4*(Q(x)-1)/Q(x)))/(4*e*x**(5*q)*Q(x))
                tv+=(abs(dh).upper()*w).upper()
    print('column subdivisions min_f TV early margin slope',i,n,
          *[float(z) for z in (low,tv,early(low),early(low)-tv-targetBound,slope)])
    return low,tv,slope
for i in (1,3):
    for n in (16,64):
        low,tv,slope=bound(i,n)
    if i==1:
        assert low>A('.0095') and tv<A('.00011') and slope>0
        assert early(A('.0095'))>A('.000228')
    else:
        assert early(low)-tv<0
        assert any(4*r[i]+r[i+1]<0 for r in rows)
        # Lower bound for variation on the rival from a fixed partition.
        assert any(r[i] < A('.0095') and a < b*(-2*r[0]).exp() < c for r in rows)
        h=[]
        for r in rows:
            x=b*(-2*r[0]).exp()
            if x>c:
                h.append(r[i]/(4*e*x**(5*q)*Q(x)))
        variation=sum(abs(t-s) for s,t in zip(h,h[1:]))
        print('rival knot variation',float(variation))
        assert variation>A('.000110')

# Homogeneous displacement and velocity columns divided by π/2.
def P(x):
    return -x**(5*q)*x.bessel_y(1+q),x**(5*q)*x.bessel_j(1+q)
def S(x):
    return -x**(5*q)*x.bessel_y(q),x**(5*q)*x.bessel_j(q)
def sub(x,y):return [t-u for t,u in zip(x,y)]
def mul(z,x):return [z*t for t in x]
def det(x,y):return x[0]*y[1]-x[1]*y[0]
# Rest under F(a)=alpha, decreasing to the central F(b). Three downward jumps.
alpha=A('2e-5')
Fb=A('.5869782958233656')/(4*e*b*b)
J=alpha-Fb
r=[P(A(t)) for t in (4,6,8)]
goal=[(alpha*t+V*s+(Y-Fb)*p)/J for t,s,p in zip(P(a),S(b),P(b))]
d,e2,z=[sub(vec,r[0]) for vec in (r[1],r[2],goal)]
den=det(d,e2)
u,v=det(z,e2)/den,det(d,z)/den
weights=[1-u-v,u,v]
assert all(w>A('.1') for w in weights)
print('Fb det weights',float(Fb),float(den),*[float(w) for w in weights])
assert all(abs(t-sum(w*col[j] for w,col in zip(weights,r))) < A('1e-32')
           for j,t in enumerate(goal))
# Algebraic obstruction and rational approximate convex combination.
R,T,L,D=z3.Reals('R T L D')
def check(label,cs,expected):
    s=z3.Solver()
    s.add(*cs)
    status=s.check()
    print('Z3',label,status)
    assert status==expected
    if status==z3.sat:
        model=s.model()
        print('witness',model[R],model[T])
        assert all(z3.is_true(model.eval(p)) for p in cs)
check('gap',[R>=L-D,L>=228,D<=110,R<=z3.RealVal('0.3')],z3.unsat)
def rat(x):return z3.RealVal(format(float(x),'.14g'))
check('step',[R==rat(u),T==rat(v),R>0,T>0,R+T<1]+[
    z3.Abs(R*rat(h)+T*rat(k)-rat(t))<z3.RealVal('1/100000000000')
    for h,k,t in zip(d,e2,z)],z3.sat)
assert all(abs(A(format(float(u),'.14g'))*h + A(format(float(v),'.14g'))*k-t) < A('1e-11')
           for h,k,t in zip(d,e2,z))
