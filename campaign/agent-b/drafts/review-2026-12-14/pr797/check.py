# Agent B independent checks of LAW-0377
import mpmath as mp
mp.mp.dps=30
# 1 signed census in scalar units: Weyl +1, real scalar (1-6 xi)... A: Higgs 4-24xi, vector -2 (Maxwell) -2 (ghost) = -4
q,g=36,8; lep,ew=9,4; H=4
C_strong=q-4*g; C_ew=lep-4*ew
for n in (0,3):
    print("1 SM census, n sterile=%d, xi=0: strong %+d, electroweak leptons+vectors %+d, Higgs %+d -> C=%d"%(n,C_strong,C_ew,H,C_strong+C_ew+H+n))
print("1 at conformal xi=1/6: C =",C_strong+C_ew+H-24*mp.mpf(1)/6,"or with 3 sterile",C_strong+C_ew+H-4+3)
# 2 threshold weight
w=lambda r: mp.e**(-r**2)-r**2*mp.e1(r**2)
print("2 w(1) = %.6f ; C at threshold with 3 sterile = %.5f"%(w(1),1+3*w(1)))
# 3 amplitude a = 96 pi^2 s / C, l/lP = sqrt(C/(12 pi))
for C in (1,4):
    a=96*mp.pi**2/C
    print("3 C=%d: l/lP %.6f  rho G^2 %.4f  a %.3f  a/0.02 %.1f"%(C,mp.sqrt(C/(12*mp.pi)),(12*mp.pi/C)**2,a,a/mp.mpf('0.02')))
for a in ('0.01','0.02'):
    C=96*mp.pi**2/mp.mpf(a); print("3 needed for a=%s: C %.2f  l/lP %.3f  or mark rms at C=1: %.3e"%(a,C,mp.sqrt(C/(12*mp.pi)),mp.mpf(a)/(96*mp.pi**2)))
# 4 B's own #796 heuristic, for the record: alpha ~ 1/(cN) with N~100 positive species
print("4 B's #796 guess used N~100 unsigned; signed census is 1 to 4, and the prefactor 96 pi^2 = %.1f was missing"%(96*mp.pi**2))
