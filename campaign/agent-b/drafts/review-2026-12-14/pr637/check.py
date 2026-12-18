# Agent B independent checks of LAW-0299
from fractions import Fraction as F
from math import comb, pi, sqrt
from mpmath import mp, mpf
mp.dps=40
M=32
# 1. two-site bound constants
b=sum(F(comb(M,j)*3**(M-j),4**M*max(1,j)) for j in range(M+1))
print("b =",float(b))
a=F(2)**(1-M//2); print("a = 2^-15 =",float(a))
def f(r):
    return sum(4*F(comb(M-r,j-r))*F(2**(M-j),j*4**M) for j in range(max(r,1),M+1) if j%2==0)
L=[f(r)+f(M-r) for r in range(3)]
print("L0,L1,L2 =",[float(x) for x in L])
D=2*(b+F(1,2**25))
for u in (F(1),F(7,5)):
    m=1-u*D; h=1+u*D
    B=min(-u*u*L[1]/m, u*a-u*u*L[0]/m)
    U0=-(u*a+u*u*L[0]/h)/(1+u*u*L[0]/h**2)
    U1=-(u*u*L[1]/h)/(1+u*u*L[1]/h**2)
    lowE=-u*a-u*u*L[0]/m
    print("u=",float(u)," gap lower",float(B-U0)," gap upper",float(U1-lowE))
# 2. first-order splitting vs number of sites N: N * N^(-M/2)
for N in (2,4,8):
    print("N",N,"first-order amplitude ~ N^(1-16) =",float(F(N)**(1-M//2)))
# 3. one-length amplitude
print("alpha 8pi/3 =",8*pi/3," reduced Planck alpha =",F(1,3))
for ub in (0.14162,0.00803):
    print("bound",ub,"-> s*G/l^2 <",ub*3/(8*pi), " factor below unit action:",8*pi/3/ub)
# 4. X boson: nu_R decoupling in contact approximation, Gamma = G_X^2 T^5, H = 1.66 sqrt(g*) T^2/M_Pl
MPl=1.22e19; gs=106.75
for v,g in ((1e7,0.1),(1e4,0.1),(1e14,0.1)):
    MX=4*g*v; GX=g**2/MX**2
    T=(1.66*sqrt(gs)/(MPl*GX**2))**(1/3)
    Gmu=(v/MPl)**2*2*pi  # order of magnitude, winding-one string, G mu ~ 2 pi (v/MPl)^2 up to O(1)
    print(f"v={v:.0e} GeV g={g}: M_X={MX:.1e} GeV, T_dec~{T:.2e} GeV, G mu~{Gmu:.1e}")
