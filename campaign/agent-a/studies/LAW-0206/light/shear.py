from flint import arb as A,ctx
from fractions import Fraction as R
from math import factorial as f
ctx.prec=256
B=8*A(2).log()/3; MP=(B/(2*A.pi())).sqrt()
rows=[(R(1,2),64,0),(1,0,64),(2,84,0),(4,0,11),(8,2,0)]
def term(n):
    r=R(f(n)**2,f(2*n+1)*n*(n-1)*(2*n+3))
    return A(str(r*sum(R(s+(2*n+1)*d,x**(n-1)) for x,s,d in rows)))
coeff=[term(n) for n in range(2,42)]
def heavy(q):
    assert 0<q<A(".2")
    z=A(0)
    for c in reversed(coeff[:-1]):z=c-q*z
    return (z+A(0,coeff[-1]*q**39))*q*q/B
def light(q,U,K):
    p=4*q*A(4).log()
    if U:p+=4*q*((U+q)/(U+4*q)).log()
    return (p+A(0,'4e-18'))*K/(6*B)
def pair(k,U,K):
    q=k*k
    return light(q,U,K)+(0 if U else heavy(4*q)-4*heavy(q))
def tick(v):
    return int((v*10**10).floor().unique_fmpz())
def cross(U,K):
    a=10**10;b=22*10**10
    while b-a>1:
        m=(a+b)//2
        if pair(A(m)/10**12,U,K)>A('.05'):b=m
        else:a=m
    l=A(a)/10**12;h=A(b)/10**12
    assert pair(l,U,K)<A('.05')<pair(h,U,K)
    return l.union(h)/MP
for n,j in [(8,8),(7,A(8)/3)]:
    print("n",n,"magnetic log lower 1e-10",tick(A(75)+j))
    for U in (0,A(1),1/A(2)):
        true=cross(U,n)
        wrong=cross(U,j)
        print("U (0 full) true lower upper charge-weighted lower upper 1e-10",float(U),
              int((true*10**10).lower().floor().unique_fmpz()),int((true*10**10).upper().ceil().unique_fmpz()),
              int((wrong*10**10).lower().floor().unique_fmpz()),int((wrong*10**10).upper().ceil().unique_fmpz()))
        if not U:continue
        bare=1-(U+A(0,'4e-18'))*n/(6*B)
        tau=1+A(1722)/(4*j)
        # tanh τ < 1, 1−tanh τ < 2 exp(−2τ)
        assert 2*(-2*(tau-A('1e-20'))).exp()<A("1e-20")
        assert U.sqrt()*(-tau+A("1e-20")).exp()<A("1e-20")
        z=2*j*((1+4*U).log()+A(0,'5e-18'))
        neg=2*j*((A(3)/2).log()-(1-A('1e-36'))*A(3).log())
        assert neg<0 and bare>0 and z<1722*A('.99')
        print('bare fraction, filtered z(.25), unfiltered z(2U) upper 1e-10',tick(bare),tick(z),tick(neg)+1)
