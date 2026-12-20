"""Certified enclosure: positive Bessel integral and dyadic contrasts."""
from flint import ctx, arb, acb
from math import prod
from fractions import Fraction as F
ctx.prec = 144
pi = arb.pi()
alpha, mu = pi/24, arb(6).sqrt()/4
def num(x):
    return arb(x.numerator)/x.denominator
def out(*l):
    for v in l:
        assert v.rad() < arb("1e-10"), v
    print(*("%.11f" % float(v) for v in l))
def response(z):
    def f(x, analytic):
        if analytic and not x.real > 0:
            return acb('nan')
        return x**5*(-alpha*x**4/z**2).exp()*x.bessel_k(2)
    lo, hi = arb(1)/2**20, 8*z.sqrt()
    mid = 2*alpha/z**2*acb.integral(f,lo,hi,rel_tol=1e-21,abs_tol=1e-23,deg_limit=120)
    assert mid.imag.contains(0)
    tail = alpha*lo**4/z**2+192*alpha/z**2*(-4096*alpha).exp()
    I = mid.real + arb(0,tail.upper())
    assert I > 0 and I < 1
    return mu/(1-I)

Z = [F(2)**j for j in [-4,-3,-2,-1,0,1,4,5,6,7,8,9]]
G = {x:response(num(x)) for x in Z}
print("z G (all logged decimals enclose to absolute 2e-10)")
for x in Z:
    print(x,end=" ")
    out(G[x])
def X(x,n=1):
    nodes=[x*2**j for j in range(n+1)]
    # exact rational coefficients
    return sum(num(prod(nodes)/prod(y-t for y in nodes if y!=t))*G[t] for t in nodes)-1
print("a X first-order, minimum normalized slow excess if feasible")
for x in Z[:5]+[F(16),F(64)]:
    v=X(x)
    print(x,end=" ")
    out(v,4*v/3) if v > 0 else out(v)
    assert v>7e-6 or v < -1e-6
for n in [2,3]:
    print(64,n,end=" ")
    out(X(F(64),n))
    assert X(F(64),n)<0
for x in Z[:5]:
    a=num(x)
    baseline=1/a
    assert (2*a*(baseline-1/(2*a))-1).contains(0)
    assert (2*a*(baseline+1/(1+a)-1/(2*a)-1/(1+2*a))-1-2*a*a/((1+a)*(1+2*a))).contains(0)
print("zero source 0; GR 0; unit pole control exact (enclosures overlap)")
x=Z[0]
a=num(x)
A,B,C=X(x),X(2*x),X(4*x)
q=B/A
assert q>1 and q<4
s=4*a*(q-1)/(4-q)
w=A*(a+s)*(2*a+s)/(2*a*a)
c=G[x]-1/a-w/(a+s)
def H(u):
    return 2*u*(u+2)/(7-u)
lo,hi=A*H(q),5*B-4*A
print("s w c sqrt(s) q")
out(s,w,c,s.sqrt(),q)
print("fourth-reading X lower=one pole, actual, upper, signed miss")
out(lo,C,hi,C-lo)
assert abs(C-lo)>1e-6
# Mixture with ratio at lower endpoint fixed. Solve for second
# using (H(t)-H(l))/(t-l) = -2+126/((7-t)*(7-l)).
l=arb(11)/10
t=7-126/((7-l)*(2+(C/A-H(l))/(q-l)))
v=(t-q)/(t-l)
print("ratio pair and lower weight")
out(l,t,v)
if l<q and t>q and t<4:
    poles=[]
    for r,fraction in [(l,v),(t,1-v)]:
        m=4*a*(r-1)/(4-r)
        poles.append((m,A*fraction*(a+m)*(2*a+m)/(2*a**2)))
    c2=G[x]-1/a-sum(j/(a+m) for m,j in poles)
    print("two-pole s1 w1 s2 w2 c")
    out(*poles[0],*poles[1],c2)
    for z in Z[:4]:
        z0=num(z)
        assert (1/z0+c2+sum(j/(z0+m) for m,j in poles)-G[z]).contains(0)
    print("a=.5 X one, two, target")
    out(*(sum(2*b*b*j/((b+m)*(2*b+m)) for m,j in terms)
          for b in [8*a] for terms in [[(s,w)],poles]),X(8*x))
    for name,terms in [("one",[(s,w)]),("two",poles)]:
        print(name,"slow potential excess at r=1, TT massive noise q=0 T=0, T=1, D4 static kernel at r=1")
        out(4*sum(j*(-m.sqrt()).exp() for m,j in terms)/3,
            sum(j/(2*m.sqrt()) for m,j in terms),
            sum(j/(2*m.sqrt())*(1+2/(m.sqrt().exp()-1)) for m,j in terms),
            sum(j*m**4*(-m.sqrt()).exp() for m,j in terms))
else:
    print("chosen ratio pair fails")
# Uniform dyadic bound and potential estimate
uv=arb('3.5')*arb('1.09')*arb('.613')*(8*22)/(7*64)/(1-arb(8*22)/(7*4096))
assert uv < arb('.925')
force=2/pi*mu*(24*(pi*alpha).sqrt()+8*pi/(3*(1-8*pi/81)))
print("uniform upper Y, potential core bound, r=1/32 ratio upper")
out(uv,force,force/32)
