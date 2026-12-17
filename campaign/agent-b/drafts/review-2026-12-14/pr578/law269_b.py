# Agent B checks for LAW-0269 (#578); rough estimates are labelled as such
import math
ln2=math.log(2)
a,b=4*ln2,10-4*ln2
inc=3*(a+b)  # random relative phases: cross terms average out
al=a*3+b*9; ca=a*3+b*0
print("coherence identity, 3 pairs: aligned/incoherent = %.4f (A: 2.4455), cancelling/incoherent = %.4f (A: .2773)"%(al/inc,ca/inc))
print("implied same-pair intensity %.4f, cross-pair correlation %.4f (= b/(a+b))"%(a+b,b/(a+b)))
# dark radiation from free soft axions
for g in (106.75,207.25):
    print("free axions with ratio 1.5 at g*=%.2f: Delta N_eff = %.2f"%(g,(10.75/1.75)*(10.75/g)**(1/3)*1.5))
# thermal relic: real scalar, Omega h^2 = m/(139.7 eV) * 10.75/g*s(T_D) ; Delta N = (4/7)(10.75/g*s)^(4/3)
ma=3.77e-3
for gs in (106.75,124.5,126.0):
    print("g*s=%.2f: Omega_a h^2 = %.2e (A: 2.31e-6), Delta N_eff = %.4f (A: .0218)"%(gs,ma/139.7*10.75/gs,4/7*(10.75/gs)**(4/3)))
# quanta per energy: thermal axion gas holding 0.3 G^4 versus a soft shell at m/2
G=1555848.307; M=2.435e18; f=(.938272*M)**.5; m=32**.5*G**2/f; H0=(G**4/(3*M**2))**.5
Ta=(30*0.3/math.pi**2)**.25*G; Ebar=2.701*Ta
print("thermal axion gas with 0.3 G^4: T_a = %.3e GeV, mean energy %.3e GeV, versus m/2 = %.0f GeV: ratio %.0f (A: ~900)"%(Ta,Ebar,m/2,Ebar/(m/2)))
# classical nonlinearity of the soft angular field (rough): lambda*n
lam=1632*(G/f)**4; n=0.3*G**4/(m/2)**4*2*math.pi**2
print("rough classical nonlinearity: lambda=%.2e, occupation n~%.1e, lambda*n ~ %.0f (>>1: classical turbulence regime)"%(lam,n,lam*n))
# radial mode branching (rough, tree level; v=f normalization)
aS=0.07
G_tt=m**3/(32*math.pi*f**2)
G_gg=49*aS**2*m**3/(72*math.pi**3*f**2)   # 7 colour triplets, low-energy theorem, m_i propto |Phi|
mL=1100.0; G_LL=2*(mL/f)**2*m/(8*math.pi)*(1-4*mL**2/m**2)**1.5
tot=G_tt+G_gg+G_LL
for lab,g in (("theta theta",G_tt),("g g (7 triplets)",G_gg),("L Lbar (1.1 TeV)",G_LL)):
    print("sigma -> %-17s Gamma=%.2e GeV  BR=%.3f  Gamma/H0=%.2e"%(lab,g,g/tot,g/H0))
print("density at which sigma decays (Gamma_tot = H, H propto rho^1/2): rho ~ %.1e of the starting density"%((tot/H0)**2))
