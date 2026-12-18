"""Arb Mellin coefficients, inverse moments and signs. Natural units ell_k=1."""
from flint import arb as A,arb_mat,ctx
from math import factorial
ctx.prec=512
pi=A.pi();a=pi/24;D=A(6).sqrt()/4;c=A(6).sqrt()/(2*pi)
b=-2*c*((A(1).digamma()-a.log())/4-A(2).log()-(A(1).digamma()+A(2).digamma())/2)
U=((b-D)/c).exp()
def G(z):return D+1/z+c*(1+U/z).log()
S=A('1.875')
for _ in range(6):
    S=(S-G(-S)/(1/S**2+c*U/(S*(S-U)))).mid()
e=A('1e-80')
assert G(-S+e)<0<G(-S-e)
S+=A(0,e)
mass=1/(1/S**2+c*U/(S*(S-U)))
P0=(1+c*U)/D**2
P1=(1+c*U)**2/D**3+c*U**2/(2*D**2)
P2=(1+c*U)**3/D**4+(1+c*U)*c*U**2/D**3+c*U**3/(3*D**2)
def line(*xs):print(' '.join(x.str(15) for x in xs))
print('D c b U atom residue')
line(D,c,b,U,S,mass)
print('moments -2 to 2 and f0 and sqrt coefficient')
line(A(1),1/D,P0,P1,P2,-P1/(8*pi),P2/(64*pi*a.sqrt()))
assert P0>mass>3 and P2>10
def poly(u):
    h=[A(1)];d=[A(0)]
    for j in range(10):
        d.append((d[-1]*(u+j)+h[-1])/(j+1))
        h.append(h[-1]*(u+j)/(j+1))
    return h,d
def dot(row,x):return sum(p*q for p,q in zip(row,x))
bd=[1,-9,16,-8]+[0]*7
def terms(k):
    u=A(k+2)/2;h,dh=poly(u)
    w=pi*u.gamma()/(a**u*2**(2*k+1)*factorial(k)*factorial(k+1))
    f=(u.digamma()-a.log())/4-A(2).log()-(A(k+1).digamma()+A(k+2).digamma())/2
    return [w*(y/4+x*f) for x,y in zip(h,dh)],[w*x/2 for x in h]
N=180
terms0=[terms(k) for k in range(N)]
def major(k):
    u=A(k+2)/2
    w=pi*u.gamma()/(a**u*2**(2*k+1)*factorial(k)*factorial(k+1))
    return 64*w*(k+12)**12*100**k
tail=2*(major(N)+major(N+1))
assert 10000*2<2*(N+1)**3 and tail<A('1e-100')
print('basis truncation bound',tail.str(6))
for i,v in enumerate([A(1),-D,D*b]):
    assert (dot(terms0[i][0],bd)-v).contains(0)
    assert (dot(terms0[i][1],bd)-(-D*c if i==2 else 0)).contains(0)
h0=poly(A(1)/2)[0]
def transform(z):
    z=A(z);p=pi*pi.sqrt()/a.sqrt()/z
    v=[p*x for x in h0]
    l=z.log();y=A(1)
    for b0,d0 in terms0:
        v=[x+y*(b1+l*d1) for x,b1,d1 in zip(v,b0,d0)]
        y*=z
    return [x+A(0,tail.upper()) for x in v]
def target(z):return 1-D/G(A(z))
rows=[poly(A(u)/2)[j] for u,j in [(1,0),(2,0),(3,0),(2,1),(3,1),(4,0)]]
rhs=[dot(row,bd) for row in rows]
fit=['.01','.1','1','10','20']
M=arb_mat(rows+[transform(z) for z in fit])
sol=M.solve(arb_mat([[v] for v in rhs+[target(z) for z in fit]]))
C=[sol[i,0] for i in range(11)]
assert all(x.rad()<A('1e-40') for x in C)
print('eleven normalized coefficients')
line(*C)
for j in rows:assert (dot(j,C)-dot(j,bd)).contains(0)
for z in fit+['.03','.3','3','15','30','100']:
    y=dot(C,transform(z));t=target(z);err=abs(y/t-1)
    print(z,y.str(11),err.str(7),'pass' if err<A('.01') else 'fail')
    assert err<A('.01') or err>A('.01')
# h=BD*(1+(u-1)*(2u-3)) for r0=2
Umat=[poly(A(i))[0] for i in range(1,12)]
X=arb_mat(Umat).solve(arb_mat([[dot(v,bd)*(1+i*(2*i-1))] for i,v in enumerate(Umat)]))
six=[X[i,0] for i in range(11)]
print('six-layer coefficients');line(*six[:6])
assert all(t.contains(0) for t in six[6:])
def cut(x,t):
    # Im B(-t+i0) / pi, strictly positive iff rho_G is negative
    v=A(0)
    for p,w in reversed(terms0):v=dot(w,x)-t*v
    return (v+A(0,(tail*sum(abs(z) for z in x)).upper()))/D
for name,x in [('original',bd),('six',six),('fit',C)]:
    for j in range(1,401):
        t=A(j)/4+A(0,'1e-24')
        y=cut(x,t)
        if y>0:
            print(name,'certified negative rho around',j/4,'radius 1e-24, Im B / pi',y.str(8))
            break
    else:raise ArithmeticError(name)
