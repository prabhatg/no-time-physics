"""Agent B independent value of LAW-0191's compositeness offset D* = lim_{m->0}[B_m(0) - 24 Z_m].
I rederived the moment form of A's series at l=1 (m=0) from the torus integral:
  A_n = 4/9 (n+1) [M_n^4 - M_{n+2}^2 <a^n b^n T>],  B_n = M_{n+1}^2 (M_n-M_{n+1})(5M_n-9M_{n+1})/2,
with M_n = <((2+cos k)/3)^n> computed by exact binomial sums (Fractions) for small n and
by the three-term recursion beyond, in 50-digit mpmath. Tail by Richardson extrapolation."""
from fractions import Fraction as Fr
from math import comb
import mpmath as mp
mp.mp.dps=50
def Mexact(n):  # <((2+c)/3)^n>, <c^j> = C(j,j/2)/2^j for even j
    return sum(Fr(comb(n,j))*Fr(2)**(n-j)*(Fr(comb(j,j//2),2**j) if j%2==0 else 0) for j in range(n+1))/Fr(3)**n
NMAX=400000
M=[mp.mpf(1),mp.mpf(2)/3]
for n in range(1,NMAX+3): M.append(((4*n+2)*M[n]-n*M[n-1])/(3*(n+1)))
for n in (5,17,40):
    assert abs(M[n]-mp.mpf(Mexact(n).numerator)/Mexact(n).denominator)<mp.mpf(10)**-40
def term(n):
    aX=lambda m:3*M[m+1]-2*M[m]
    a1mX2=lambda m:-9*M[m+2]+12*M[m+1]-3*M[m]
    a1pX=lambda m:3*M[m+1]-M[m]
    T=aX(n+1)*aX(n+1)-a1mX2(n)*a1mX2(n)/9+a1mX2(n)*a1pX(n+1)/2
    A=mp.mpf(4)/9*(n+1)*(M[n]**4-M[n+2]**2*T)
    B=M[n+1]**2*(M[n]-M[n+1])*(5*M[n]-9*M[n+1])/2
    return A+B
S=mp.mpf(0); part={}
marks=[25000,50000,100000,200000,400000]
for n in range(NMAX):
    S+=term(n)
    if n+1 in marks: part[n+1]=S
for N in marks: print('partial sum to %7d: %s'%(N,mp.nstr(part[N],15)))
# tail ~ c1/N + c2/N^2 + c3/N^3 : Richardson on doubling sequence
R=[part[N] for N in marks]
for k in (1,2,3):
    R=[(2**k*R[i+1]-R[i])/(2**k-1) for i in range(len(R)-1)]
    print('Richardson order',k,[mp.nstr(x,13) for x in R])
print('A interval: 0.633670164018 < D* < 0.633670164612')
