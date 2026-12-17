# Agent B independent checks for LAW-0262 (numerical estimates unless stated)
import mpmath as mp
mp.mp.dps=30
F=float
M=mp.mpf('2.435e18'); f=mp.sqrt(M*mp.mpf('0.938272')); G=mp.mpf('1555850')
H2=G**4/(3*M**2); v=mp.mpf(246)
print("H_inf^2 = %.3e GeV^2"%F(H2))
# 1. A's two-loop hazard from L mass ~ Phi with singlet at M_S=G
mL=mp.mpf(1100)
for y in ('0.16','0.32'):
  y=mp.mpf(y); d2=(mL/f)**2*y**2*G**2/(16*mp.pi**2)**2
  print("M_S=G, y=%.2f: delta m^2=%.2e GeV^2, ratio to H^2=%.2e"%(F(y),F(d2),F(d2/H2)))
# 2. lighter singlet: splitting delta=y^2 v^2/(2 M_S) fixed; Higgs threshold y M_S/(2 sqrt2 pi); two-loop with L~Phi
print("Singlet mass vs coupling at fixed neutral splitting")
for delta_keV in (600,1000,2000):
  dl=mp.mpf(delta_keV)*1e-6
  for MS in (mp.mpf('2e3'),mp.mpf('1e4'),mp.mpf('1e5'),G):
    y=mp.sqrt(2*dl*MS)/v
    thr=y*MS/(2*mp.sqrt(2)*mp.pi)
    d2=(mL/f)**2*y**2*MS**2/(16*mp.pi**2)**2
    print("  delta=%4d keV M_S=%.0e: y=%.4f Higgs threshold %.0f GeV, (if L~Phi) ratio to H^2=%.1e"%(delta_keV,F(MS),F(y),F(thr),F(d2/H2)))
# 3. perturbative QCD lower bound on c=(rho-3P)/T^4: c = (1/3)(1+5nf/12) b0 alpha_s^2 (leading order)
def alpha(mu):
  a=1/mp.mpf('0.1180'); mz=mp.mpf('91.1876'); mt=mp.mpf(172.5); mb=mp.mpf(4.18)
  if mu>=mt: return 1/(a+(mp.mpf(23)/3)/(2*mp.pi)*mp.log(mt/mz)+7/(2*mp.pi)*mp.log(mu/mt))
  if mu>=mb: return 1/(a+(mp.mpf(23)/3)/(2*mp.pi)*mp.log(mu/mz))
  return 1/(a-(mp.mpf(23)/3)/(2*mp.pi)*mp.log(mz/mb)+(mp.mpf(25)/3)/(2*mp.pi)*mp.log(mu/mb))
print("QCD leading-order trace c(T) (scale mu=2 pi T):")
for T in (5,50,500,5e3,5e4,5e5,1.5e6):
  T=mp.mpf(T); mu=2*mp.pi*T
  nf=6 if mu>172.5 else (5 if mu>4.18 else 4)
  b0=11-mp.mpf(2)*nf/3; a=alpha(mu)
  c=(1+mp.mpf(5)*nf/12)*b0*a**2/3
  print("  T=%.0e GeV nf=%d alpha=%.4f c=%.4f  m_tilt/H>=%.0f"%(F(T),nf,F(a),F(c),F(7495*mp.sqrt(c))))
# 4. sudden-preparation worst case: angle displaced from the tilt minimum when a full radiation bath already exists at T_i.
# Number set at release with m_tilt ~ 7495 sqrt(c) H (not 3H), so Y ~ m_tilt f^2 theta^2/(2 s) ∝ sqrt(c(T_i))/T_i.
# Normalise to A's LAW-0262 cold-minimum start at 2500 GeV (displacement pi/2): F=2.06e-4.
FA=mp.mpf('2.06e-4'); TA=mp.mpf(2500)
def cfun(T):
  mu=2*mp.pi*mp.mpf(T); nf=6 if mu>172.5 else (5 if mu>4.18 else 4)
  return (1+mp.mpf(5)*nf/12)*(11-mp.mpf(2)*nf/3)*alpha(mu)**2/3
print("Sudden-preparation scaling F(T_i)=F_A*(2500/T_i)*sqrt(c_i/c_2500), displacement pi/2:")
for Ti in (2500,6e4,2e5,1.5e6):
  print("  T_i=%.1e GeV: F<=%.1e"%(Ti,F(FA*(TA/Ti)*mp.sqrt(cfun(Ti)/cfun(TA)))))
print("  Gradual switch-on (bath fraction growing through reheating): release at m_tilt~3H, then entropy injection dilutes further; far smaller.")
# 5. proton lifetime for gauge-boson exchange at A's split-spectrum meeting scale (order of magnitude, A_L and matrix elements ~1)
MX=mp.mpf('6.55e15'); aG=mp.mpf(1)/40; mp_=mp.mpf('0.938272')
tau=MX**4/(aG**2*mp_**5)*mp.mpf('6.582e-25')/mp.mpf('3.156e7')
print("p->e+pi0 rough lifetime at M_X=6.55e15 GeV, alpha_G=1/40: %.1e yr (Super-K bound 2.4e34 yr; Hyper-K reach ~1e35)"%F(tau))
