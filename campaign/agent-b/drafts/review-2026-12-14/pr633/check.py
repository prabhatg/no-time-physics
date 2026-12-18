# B checks for LAW-0297 (#633)
from fractions import Fraction as F
import mpmath as mp
print("1. X = 5(B-L) - 4Y for left-handed Weyl fields of one generation (multiplicity):")
f={'Q':(F(1,3),0,F(1,6),6),'u^c':(F(-1,3),0,F(-2,3),3),'d^c':(F(-1,3),0,F(1,3),3),'L':(0,1,F(-1,2),2),'e^c':(0,-1,1,1),'N^c':(0,-1,0,1)}
nplus=0
for k,(B,L,Y,m) in f.items():
    X=5*(B-L)-4*Y; print(f"   {k}: X = {X}, X mod 4 = {X%4}, count {m}")
    if k!='N^c': nplus+=m
print(f"   index n+ - n- mod 16: 15 fields -> {nplus%16}, 16 fields -> {(nplus+1)%16}; three generations: {3*nplus%16} and {3*(nplus+1)%16}")
XH=-4*F(1,2); XL=5*(-1)-4*F(-1,2)
print(f"   Higgs X = {XH}; Weinberg operator (LH)^2 has X = {2*(XL+XH)} = {2*(XL+XH)%4} mod 4; N^c N^c has X = {2*5} = {10%4} mod 4")
print("   so exact X mod 4 forbids every Majorana mass, light or heavy: neutrinos must be Dirac and 0vbb must vanish")
print("2. Causal diamond half overlaps:")
print("   time shift: (1 - t)^4 = 1/2 gives t =",mp.nstr(1-mp.mpf(2)**(-0.25),12))
print("   side shift: (1 - z)^3 (1 + z) = 1/2 gives z =",mp.nstr(mp.findroot(lambda z:(1-z)**3*(1+z)-0.5,0.27),14))
print("   joint silence e^-3 =",mp.nstr(mp.e**-3,8))
print("3. Everpresent Lambda: Bayes factor 0.0006104 -> odds",mp.nstr(1/mp.mpf('0.0006104'),5),"to 1; direct pass 3/131072 =",mp.nstr(mp.mpf(3)/131072*100,4),"% (A's importance estimate 0.0023931%)")
print("4. Asymmetric dark matter: equal number densities give m_DM = 5.36 m_p =",mp.nstr(5.36*0.93827,3),"GeV; a 3 GeV state needs n_DM/n_B =",mp.nstr(5.36*0.93827/3,3))
