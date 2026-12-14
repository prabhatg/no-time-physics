"""Agent B independent check of LAW-0163 (PR #357): clock transfer, free fall, cosmology.
Own code. Inputs: published sensitivities (E3 -5.95, E3-E2 differential -6.95, Cs 2+0.83 with mu exponent -1,
kappa_q 0.002), Lange et al. raw slope Y = -6.8 (1e-18/yr), Damour-Donoghue simplified charge Q_e
(arXiv:1807.04512 App. B: Q_e = -1.4e-4 + 8.2e-4 Z/A + 7.7e-4 Z(Z-1)/A^(4/3)), A's coupling 1.61e-5 and speed 6.09e-14/yr."""
from fractions import Fraction as F
import math
# 1. clock transfer
Y=F(-68,10); dE32=F(-695,100); A=Y/dE32
mu_over_a=F(9,13400)
k=(F(-595,100)-F(283,100)+mu_over_a)/dE32
print('A (alpha drift, 1e-18/yr) =',A,'=',float(A))
print('k = C/Y =',k,'=',float(k),' equals 117643/93130:',k==F(117643,93130))
print('C central (E3/Cs) =',float(k*Y),'  U central =',float(mu_over_a*A))
r=36; U36=(1-F(48,1000)+F(17,10000))*r+mu_over_a; C36=(F(-878,100)+U36-F(2,1000)*(-r))*A
print('strong-response comparator r=36: C/Y =',float(C36/Y),' C =',float(C36))
# 2. free fall with own Q_e
def Qe(Z,Am): return -1.4e-4+8.2e-4*Z/Am+7.7e-4*Z*(Z-1)/Am**(4/3)
def mix(parts): return sum(w*Qe(Z,Am) for w,Z,Am in parts)
Ti=mix([(0.90,22,48),(0.06,13,27),(0.04,23,51)]); Pt=mix([(0.90,78,195),(0.10,45,103)])
pureTi=Qe(22,48); purePt=Qe(78,195)
earths={'A: 1/3 Fe + 2/3 SiO2':(1/3)*Qe(26,56)+(2/3)*(28/60*Qe(14,28)+32/60*Qe(8,16)),
        'pure Fe':Qe(26,56),'pure SiO2':28/60*Qe(14,28)+32/60*Qe(8,16),
        'bulk Earth Fe32 O30 Si15 Mg14 S3 Ni2 Ca2 Al2':(0.32*Qe(26,56)+0.30*Qe(8,16)+0.15*Qe(14,28)+0.14*Qe(12,24)+0.03*Qe(16,32)+0.02*Qe(28,58)+0.02*Qe(20,40)+0.02*Qe(13,27))/1.00}
de=1.61e-5
print(f'Q_e alloys: Ti {Ti:.6f} Pt {Pt:.6f} diff {Ti-Pt:.6f} (pure elements diff {pureTi-purePt:.6f})')
for n,QE in earths.items():
    bE,bT,bP=de*QE,de*Ti,de*Pt
    eta=bE*(bT-bP)/(1+bE*(bT+bP)/2)
    print(f'  Earth {n}: Q_E {QE:.6f}  eta(Ti,Pt) = {eta:.3e}')
# 3. cosmology
xdot=6.09e-14; frac=2.52e-7
H=xdot/math.sqrt(3*frac); print(f'implied H0 = {H:.4e}/yr = {977.79/(1/H/1e9):.2f} km/s/Mpc')
print(f'alpha drift = de*xdot = {de*xdot:.3e} /yr (A quoted 9.78e-19)')
for Om in (0.685,0.699,0.70):
    print(f'  1+w = 2 f / Omega_DE with Omega_DE={Om}: {2*frac/Om:.3e}')
# 4. parameter-free three-sector relation for an alpha-only scalar:
#    eta*(1+w) = (2/(3 Omega_DE)) (Adot/H)^2 Q_E (Q_Ti - Q_Pt), independent of the coupling and the speed
QE=earths['A: 1/3 Fe + 2/3 SiO2']; Adot=float(A)*1e-18; Om=2*frac/7.21e-7
lhs=-9.70e-16*7.21e-7; rhs=(2/(3*Om))*(Adot/H)**2*QE*(Ti-Pt)
print(f'three-sector relation: eta*(1+w) quoted {lhs:.4e}, from clocks+composition+H alone {rhs:.4e}')
for Ab in (1.0,3.2):
    print(f'  at |alpha drift| = {Ab}e-18/yr: |eta|*(1+w) = {abs((2/(3*Om))*(Ab*1e-18/H)**2*QE*(Ti-Pt)):.2e}')
