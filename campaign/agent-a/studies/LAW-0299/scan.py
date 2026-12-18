"""All couplings comparison and certified brackets for the original one-cell cap."""
from math import comb
from fractions import Fraction as F
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from flint import fmpz_poly as Poly

# Pole coupling with J distributed Bin(31,1/2).
for sign in (1,-1):
    for k in range(33):
        assert sum(comb(31,j) for j in range(32)
                   if j+(j%2 if sign==1 else 1-j%2)==k)==comb(32,k)*(1+sign*(-1)**k)//2
print('Both parity pole couplings verified')

def polynomials(r,sign=0):
    A,B=Poly([0]),Poly([1])
    for j in range(r+1):
        w=comb(r,j)*(1+sign*(-1)**j)
        if w:
            z=Poly([31-r+2*j,1])
            A,B=A*z+w*B,B*z
    return A,2**r*B

An,Bn=polynomials(32,-1)
Ac,Bc=polynomials(31)
Ap,Bp=polynomials(32,1)
x=Poly([31,1])
# Verify sign of R+ - R- between the first two poles.
assert (Ap*Bn-An*Bp).degree()==0 and (Ap*Bn-An*Bp)[0]>0
H=(x*x-1)*An*Bc-x*x*Ac*Bn
assert H.degree()==45 and H[0]<0 and all(k>0 for k in H.coeffs()[1:])
print('Crossing coefficients: negative constant, 45 strictly positive higher coefficients')

def outward(q,rounding):
    with localcontext() as ctx:
        ctx.prec=14
        ctx.rounding=rounding
        return Decimal(q.numerator)/Decimal(q.denominator)
def report(label,a,b):
    assert 0<a<b and b-a<a/10**16
    print(label,outward(a,ROUND_FLOOR),outward(b,ROUND_CEILING))

def bisect(start,end,negative,bits):
    assert negative(start) and not negative(end)
    for _ in range(bits):
        z=(start+end)/2
        if negative(z):start=z
        else:end=z
    assert negative(start) and not negative(end)
    return start,end

def ev(P,s):
    # Exact homogeneous evaluation of a polynomial at a rational.
    a,b=s.numerator,s.denominator
    D=1
    A=0
    for k in reversed(P.coeffs()):
        A=A*a+int(k)*D
        D*=b
    return F(A,D//b)
s0,s1=bisect(F(0),F(1),lambda s: ev(H,s)<0,105)
report('crossing x',31+s0,31+s1)
def square(s):return (31+s)*ev(Bn,s)/ev(An,s)
lo,hi=square(s0),square(s1)
u0,u1=bisect(F(30),F(31),lambda u:u*u<lo,96)
assert u0*u0<lo<hi<u1*u1
report('crossing g/t',u0,u1)

# Integer pole sums, no rounded roots.
def branch(u,r,sign):
    weights=[(2*j-r,comb(r,j)*(1+sign*(-1)**j)) for j in range(r+1)
             if 1+sign*(-1)**j]
    m=u.numerator**2
    n=u.denominator**2
    def negative(z):
        p,d=z.numerator,z.denominator
        a,b=0,1
        for offset,w in weights:
            y=p+offset*d
            a,b=a*y+b*w,b*y
        if sign:
            return m*d*d*a>n*p*b*2**r
        return m*p*d*d*a>n*(p*p-d*d)*b*2**r
    return bisect(F(31+sign),F(33)+u,negative,144 if u<=50 else 288)

print('g/t=0 charged 1 neutral 2 (both unique global maxima)')
for v in ['1','10','29','30','30.44','30.45','31','31.45','31.47','32','40','100','1000']:
    u=F(v)
    X,C,N=[branch(u,32 if j else 31,j) for j in (1,0,-1)]
    assert (u<u0 and C[0]>N[1]) or (u>u1 and N[0]>C[1])
    for name,root,peak in [('charged',C,1),('neutral',N,2)]:
        a,b=X[0]-root[1],X[1]-root[0]
        assert b<peak
        report(v+' '+name,a,b)
