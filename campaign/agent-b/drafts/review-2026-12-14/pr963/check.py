import numpy as np, scipy.linalg as sl
hb=1.054571817e-34; c=299792458.; g=9.80665; eV=1.602176634e-19; h=2*np.pi*hb
print("1. spin-gravity")
E=hb*g/c; print("  hbar g/c = %.5e eV"%(E/eV))
for k in [0.5,1]: print("  k=%.1f free gap %.5f nHz"%(k,2*k*E/h*1e9))
print("  neutron limit 5.3e-22 eV / k=1/2 gap = %.2f"%(5.3e-22/(E/eV)))
print("2. chiral algebra: m=2(l+r)=4 s sinh(eta), Lambda=-12 l r=12 s^2")
s,eta=0.3,0.7; l=s*np.exp(eta); r=-s*np.exp(-eta); print("  ",2*(l+r),4*s*np.sinh(eta),-12*l*r,12*s*s)
# Dirac check: -1/2 (g^a g_a Q + g_a Q g^a) = -2(l+r) on psi-bar psi
g0=np.array([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]],complex)
sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]])]
gs=[g0]+[np.block([[np.zeros((2,2)),si],[-si,np.zeros((2,2))]]) for si in sig]
eta_m=np.diag([1,-1,-1,-1]); g5=1j*gs[0]@gs[1]@gs[2]@gs[3]
PL=(np.eye(4)-g5)/2; PR=(np.eye(4)+g5)/2; Q=l*PL+r*PR
S=sum(eta_m[a,a]*(gs[a]@gs[a]@Q+gs[a]@Q@gs[a]) for a in range(4))
print("  -1/2 sum(g^a g_a Q + g_a Q g^a) = %s x I  (expect -2(l+r)=%.6f)"%(np.round(np.diag(-0.5*S).real,6),-2*(l+r)))
print("3. masses: equal spacing in eta -> m_tau ~ m_mu^2/m_e (geometric) for huge eta")
me,mmu,mtau=0.51099895,105.6583755,1776.86
Lam=1.1e-52; s_=np.sqrt(Lam/12)
lam=lambda m: m*1e6*eV/(hb*c)  # inverse reduced Compton length, m^-1
etas=[np.arcsinh(lam(m)/(4*s_)) for m in (me,mmu)]
eta_t=2*etas[1]-etas[0]; mt=4*s_*np.sinh(eta_t)*hb*c/eV/1e9
print("  eta_e=%.4f eta_mu=%.4f -> m_tau=%.3f GeV (A 21.85; mmu^2/me=%.3f GeV)"%(etas[0],etas[1],mt,mmu**2/me/1e3))
print("4. swapped return C=1+m^2L^2/8 sinc^2(sL)")
m,sL=0.8,0.37; ss=0.5; L=sL/ss; x=np.exp(np.arcsinh(m/(4*ss)))
W=np.cos(sL)*np.eye(2)-1j*np.sin(sL)*np.array([[0,1/x],[x,0]]); J=np.array([[0,1],[1,0]])
C=0.5*np.trace(W@J@np.linalg.inv(W)@J).real; print("  numeric %.10f formula %.10f"%(C,1+m**2*L**2/8*np.sinc(sL/np.pi)**2))
print("5. GP-B coefficient and likelihood")
a=37.2/39.2; u=7.2/39.2; print("  coef %.4f +- %.4f; L(1)/L(0)=%.3e"%(a,u,np.exp((a/u)**2/2-((1-a)/u)**2/2)))
print("6. strong-CP consequence if the same chiral phase reaches quarks")
GMs=1.32712440018e20; au=1.495978707e11; e=0.0167086
p=GMs/(c**2*au); amp=e*p; print("  Phi_sun/c^2 at 1 AU %.4e; annual amplitude %.3e"%(p,amp))
print("  d_n amplitude = 2.4e-16 * %.3e = %.2e e cm (nEDM 2020: 0.0 +- 1.1 +- 0.2 e-26)"%(amp,2.4e-16*amp))
gal=(230e3/c)**2; print("  galactic |Phi|/c^2 ~ v^2/c^2 = %.2e -> d_n %.1e e cm if referenced to infinity"%(gal,2.4e-16*gal))
print("  Earth surface GM/(c^2 R) = %.3e -> d_n %.1e"%(3.986004418e14/(c**2*6.371e6),2.4e-16*3.986004418e14/(c**2*6.371e6)))
