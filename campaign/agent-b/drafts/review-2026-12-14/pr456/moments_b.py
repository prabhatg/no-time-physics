"""Agent B, LAW-0210 review. Independent spectral moments M0 = sum Int J dt, M1 = sum Int t J dt for the uncompensated
k=5 control (A's case 5 0 0), using Agent B's own LAW-0208 allocation code (ceil_lib.py, from ceiling_b.py) at A's
fitted mass and multiplier. Then W = Z M1/M0^2 and the critical ratio pi^2 M1/M0^2. NUMERICAL (mpmath, 25 digits)."""
import mpmath as mp
from ceil_lib import *
M=mp.mpf('53.96917635681'); g=mp.mpf('16.05202139442')
R=rows(5,M); st=ch=M0=M1=0
for a,n,T,J in R:
    S=endpoint(a,T,J,g); pts=[S*j/6 for j in range(7)]
    b=lambda s: mp.sqrt(-mp.expm1(-s))
    st+=n*mp.quad(lambda s: T(b(s))*a*mp.e**s,pts); ch+=n*mp.quad(lambda s: J(b(s)),pts)
    M0+=n*mp.quad(lambda s: J(b(s))*a*mp.e**s,pts); M1+=n*mp.quad(lambda s: J(b(s))*(a*mp.e**s)**2,pts)
print("stress", mp.nstr(st,12), "target B-1/3", mp.nstr(Bp,12))
print("z/Z", mp.nstr(ch/Z,12))
print("M0", mp.nstr(M0,12), "(A 39.60132482588)")
print("M1", mp.nstr(M1,12), "(A 158.9347475140)")
print("C=Z/M0", mp.nstr(Z/M0,12), "(A 43.48453419376)")
print("W=Z M1/M0^2", mp.nstr(Z*M1/M0**2,12), "(A 174.5195013862)")
print("pi^2 M1/M0^2", mp.nstr(mp.pi**2*M1/M0**2,12), "(A 1.000228376965)")
