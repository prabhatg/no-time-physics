# Agent B independent checks for LAW-0261 (numerical unless stated)
import mpmath as mp
mp.mp.dps=40
F=float
M=mp.mpf('2.435e18'); mp_=mp.mpf('0.938272'); f=mp.sqrt(M*mp_)
G=mp.mpf('1555850'); beta=1/mp.sqrt(6); eps=beta*f/M
W=G**2/f; m=mp.sqrt(32)*W
print("f=%.6e GeV, eps=%.4e, W=%.2f GeV, m_sigma=%.1f GeV"%(F(f),F(eps),F(W),F(m)))
# 1. narrow-line gain identity
D0=m**2*f**2/32; Gam=m**3/(32*mp.pi*f**2); H=mp.sqrt(D0/3)/M
K=32*mp.pi**2*Gam*D0/(H*m**4)
print("D0/G^4=%.12f  K=%.4e  closed form pi*sqrt3*M/(sqrt32 f)=%.4e  2KH/m=%.6f pi/16=%.6f"%(F(D0/G**4),F(K),F(mp.pi*mp.sqrt(3)*M/(mp.sqrt(32)*f)),F(2*K*H/m),F(mp.pi/16)))
print("Gam/H=%.3e (narrow line width ~Gam/m=%.3e) -> stimulated rate/m ~ (pi/16)/eps_line"%(F(Gam/H),F(Gam/m)))
# 2. trace tilt pinning: V=eps*sin(th)*(rho-3p), rho-3p=c T^4 ; m_t^2=eps c T^4/f^2 ; H=pi sqrt(g/90) T^2/M
def mt_over_H(c,g): return mp.sqrt(eps*c)*M/(f*mp.pi*mp.sqrt(g/90))
for g in (106.75,75,17.25):
  print("g=%.2f: m_tilt/H = %.1f*sqrt(c); c_min for m/H=1: %.2e"%(g,F(mt_over_H(1,g)),F(1/mt_over_H(1,g)**2)))
for c in ('1e-3','1e-2','1e-1'):
  print("  c=%s: m/H=%.0f (g=106.75)"%(c,F(mt_over_H(mp.mpf(c),106.75))))
# 3. where QCD chi overtakes the tilt: eps c T^4 = chi0/(1+(T/.155)^8)
chi0=mp.mpf('0.0755')**4
for c in ('0.01','0.1','0.3','1'):
  cc=mp.mpf(c); Tx=mp.findroot(lambda T: eps*cc*T**4-chi0/(1+(T/mp.mpf('.155'))**8),2)
  print("  c=%s: chi=tilt at T=%.3f GeV"%(c,F(Tx)))
# 4. adiabatic lag bound on relic: minimum moves by pi/2 within ~1 Hubble time; lag ~ (H/m)^2*pi/2
F1=mp.mpf('5.75e-4')  # LAW-0261 one-radian fraction (n=4)
for mh in (240,750):
  lag=(mp.pi/2)/mh**2
  print("  m/H=%d: lag amplitude <= %.2e rad -> relic <= %.1e of DM (lag treated as free amplitude; true value exponentially smaller)"%(mh,F(lag),F(F1*lag**2)))
# 5. today's in-matter angle shift eps*rho/chi
for name,rho in (("lab 5 g/cc",5*mp.mpf('4.3e-18')),("NS core 1e15 g/cc",mp.mpf('1e15')*mp.mpf('4.3e-18'))):
  print("  theta shift in %s: %.1e"%(name,F(eps*rho/chi0)))
# 6. axion as dark matter in post-inflation string scenario (if no tilt): F ~ (m_DM/m)^(7/6)
ma=chi0**mp.mpf('0.5')/f
print("m_a=%.4f meV, nu=%.3f THz"%(F(ma*1e12),F(ma*1e9/mp.mpf('4.135667696e-15')/1e12)))
for mdm in ('0.040','0.18','0.45','1.0'):
  print("  string scenario, full-DM mass %s meV -> fraction %.3f"%(mdm,F((mp.mpf(mdm)/(ma*1e12))**(mp.mpf(7)/6))))
# 7. post-inflation average misalignment theta_eff=2.155 (anharmonic)
print("  post-inflation misalignment fraction ~ %.2e"%F(F1*mp.mpf('2.155')**2))
# 8. thermal axion: Gamma/H at T for gluon scattering ~ alpha^3 T^3/f^2 *c0 ; c0~1e-? use alpha=0.03 at PeV
for T in (1e4,1e6):
  T=mp.mpf(T); a3=mp.mpf('0.03')**3
  print("  T=%.0e: Gamma_ag/H ~ %.1e (order of magnitude, alpha_s=.03, unit coefficient)"%(F(T),F(a3*T**3/f**2/(mp.pi*mp.sqrt(106.75/90)*T**2/M))))
# 9. one-loop unification mismatch with an extra Dirac multiplet at threshold mT
import math
a1,a2,a3=59.0,29.57,8.47; MZ=91.1876
bSM=(41/10,-19/6,-7.0)
def run(db,mT):
  # find t where alpha1^-1=alpha2^-1, return mismatch alpha3^-1-alpha1^-1 and scale
  tT=math.log(mT/MZ)
  def inv(i,t):
    b=bSM[i]; base=(a1,a2,a3)[i]
    v=base-b/(2*math.pi)*t
    if t>tT: v-=db[i]/(2*math.pi)*(t-tT)
    return v
  lo,hi=0.0,80.0
  for _ in range(200):
    mid=(lo+hi)/2
    if inv(0,mid)-inv(1,mid)>0: lo=mid
    else: hi=mid
  return inv(2,lo)-inv(0,lo), math.log10(MZ*math.exp(lo))
print("SM: mismatch %.2f at 10^%.2f"%run((0,0,0),1e3))
print("lone Dirac (3,1,-1/3) at 60 TeV: %.2f at 10^%.2f"%run((4/15,0,2/3),6e4))
for mT in (1.1e3,6e4):
  print("Dirac doublet (1,2,1/2) at %.0f GeV: %.2f at 10^%.2f"%((mT,)+run((2/5,2/3,0),mT)))
