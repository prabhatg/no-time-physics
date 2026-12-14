"""Agent B independent check of LAW-0164 (PR #359). Own code.
1. Attractor-swap relation, symbolic. 2. Strong-response bands from own Damour-Donoghue charges
(arXiv:1807.04512 App. B, unprimed): Q_mh=0.093-0.036/A^(1/3)-0.02(A-2Z)^2/A^2-1.4e-4 Z(Z-1)/A^(4/3),
Q_dm=0.0017(A-2Z)/A, Q_me=5.5e-4 Z/A, Q_e=-1.4e-4+8.2e-4 Z/A+7.7e-4 Z(Z-1)/A^(4/3).
Response b = d_e[Q_e + r(1-Q_mh-Q_dm-Q_me)] with d_h=d_delta=d_l=0, d_e=1.61e-5.
3. Orders of magnitude for the two stability failures."""
import sympy as sp, math
bi,bj,x,H=sp.symbols('b_i b_j xdot H',positive=True)
Ri=(1+bi**2)/(1+bi*bj); Rj=(1+bi*bj)/(1+bj**2)   # a_i/a_j with attractor of composition i, then j
eta=lambda R: 2*(R-1)/(R+1)
print('R_s = (2+eta_s)/(2-eta_s) recovers a_i/a_j:',sp.simplify((2+eta(Ri))/(2-eta(Ri))-Ri)==0)
OmW=sp.Rational(2,3)*x**2/H**2      # Omega_DE (1+w) for a canonical field, chi = phi/(sqrt2 M)
t=(bi-bj)*x/H
lhs=sp.Rational(3,2)*OmW*(Ri-2+1/Rj)**2; rhs=t**2*(Ri/Rj-1)
print('relation (3/2)Om(1+w)(R_i-2+1/R_j)^2 = t^2(R_i/R_j-1) holds identically:',sp.simplify(lhs-rhs)==0)
print('  R_i-2+1/R_j =',sp.factor(Ri-2+1/Rj),';  R_i/R_j-1 =',sp.factor(Ri/Rj-1))
# 2. bands
def Q(Z,A):
    return (0.093-0.036/A**(1/3)-0.02*(A-2*Z)**2/A**2-1.4e-4*Z*(Z-1)/A**(4/3), 0.0017*(A-2*Z)/A, 5.5e-4*Z/A,
            -1.4e-4+8.2e-4*Z/A+7.7e-4*Z*(Z-1)/A**(4/3))
def mix(parts): 
    qs=[Q(Z,A) for _,Z,A in parts]; return tuple(sum(w*q[k] for (w,_,_),q in zip(parts,qs)) for k in range(4))
Ti=mix([(0.90,22,48),(0.06,13,27),(0.04,23,51)]); Pt=mix([(0.90,78,195),(0.10,45,103)])
Earth=tuple((1/3)*a+(2/3)*(28/60*b+32/60*c) for a,b,c in zip(Q(26,56),Q(14,28),Q(8,16)))
Be,Tip,Al=Q(4,9),Q(22,48),Q(13,27)
de=1.61e-5
B=lambda q,r: de*(q[3]+r*(1-q[0]-q[1]-q[2]))
def et(a,b,r): bE=B(Earth,r); return bE*(B(a,r)-B(b,r))/(1+bE*(B(a,r)+B(b,r))/2)
lo,hi=-7.6e-15,4.6e-15
import numpy as np
rs=np.linspace(-1,1.5,2500001); ok=[lo<=et(Ti,Pt,r)<=hi for r in rs]
bands=[];start=None
for r,o in zip(rs,ok):
    if o and start is None: start=r
    if not o and start is not None: bands.append((start,prev)); start=None
    prev=r
if start is not None: bands.append((start,prev))
print('Ti-Pt allowed r bands (own charges, grid 1e-6):',[(round(a,5),round(b,5)) for a,b in bands])
print(f'eta Ti-Pt at r=0: {et(Ti,Pt,0):.4e}; at r=0.08: {et(Ti,Pt,0.08):.3e}; at r=36: {et(Ti,Pt,36):.3e}')
for name,(a,b),lim in [('Be-Ti',(Be,Tip),(0.3,1.8)),('Be-Al',(Be,Al),(-0.7,1.3))]:
    cut=abs(lim[0])+2*lim[1]
    vals=[et(a,b,r)*1e13 for r in np.linspace(bands[-1][0],bands[-1][1],201)]
    print(f'{name}: eta on high band {min(vals):.3f}..{max(vals):.3f} e-13 vs |center|+2sigma {cut:.1f} -> removed: {min(abs(v) for v in vals)>cut}; at r=0: {et(a,b,0):.3e}')
w=bands[0]; print(f'low band half-width relative to natural r~36: 1 part in {36/((w[1]-w[0])/2):.0f}')
# 3. stability orders of magnitude
me=0.51099895e6; alpha=1/137.036; rho=2.5e-11  # eV^4
print(f'electron loop: alpha m_e^4/(64 pi^2) = {alpha*me**4/(64*math.pi**2):.2e} eV^4 = {alpha*me**4/(64*math.pi**2)/rho:.1e} rho_DE per unit ln alpha; times d_e: {de*alpha*me**4/(64*math.pi**2)/rho:.1e}')
b0=3*18-2*6; g2=0.5; Mgut=2e16*1e9
L=Mgut*math.exp(-8*math.pi**2/(b0*g2)); print(f'E7 with two 56s: b0={b0}; benchmark g^2=0.5 at 2e16 GeV -> Lambda_h ~ {L/1e9:.1e} GeV, Lambda^4/rho_DE ~ 1e{math.log10(L**4/rho):.0f}')
