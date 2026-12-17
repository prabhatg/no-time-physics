# Agent B deep-review checks (2026-12-17)
import mpmath as mp
F=float
mp.mp.dps=25
M=mp.mpf('2.435e18'); mp_=mp.mpf('0.93827'); f=mp.sqrt(M*mp_)
chi=mp.mpf('0.0755')**4; hc=mp.mpf('197.32698')  # meV*um
print("f=sqrt(M m_p) =",f,"GeV; chi =",chi)
# 1 induced theta from a linear trace coupling ln A = Y/(sqrt6 M) if QCD vacuum energy is not cancelled in the matter frame
for G2 in ('0.006','0.012','0.018'):   # gluon condensate <(alpha_s/pi)G^2> GeV^4
    rho=mp.mpf(9)/32*mp.mpf(G2)            # |QCD vacuum energy| GeV^4
    dth=4*rho*f/(mp.sqrt(6)*M*chi)
    print(f"gluon condensate {G2}: |eps_vac|={F(rho):.4e} GeV^4 -> induced theta {F(dth):.3e} (nEDM bound ~1e-10, ratio {F(dth/1e-10):.0f}x)")
rhoL=mp.mpf('2.5e-47'); print("same with only rho_Lambda:",4*rhoL*f/(mp.sqrt(6)*M*chi))
# 2 data-only window for 'scalaron = QCD axion', single sector, absolute contour crossing 54.034 um
L=mp.mpf('54.034')
for S in (1,1.5):
    for n in (1,2):
        K=mp.sqrt(n)*mp.mpf(75.5)**2/1000
        fmax=K*L/hc; mmin=hc/L; mmax=K/S
        print(f"S={S} n={n}: f9 in [{S},{F(fmax):.4f}]  m in [{F(mmin):.4f},{F(mmax):.4f}] meV  ranges {F(hc/mmax):.2f}-{L} um  width log(f)={F(mp.log(fmax/S)):.3f}")
print("f0/1e9 =",f/1e9," sits inside single-sector window")
# 3 misalignment fraction at f0
for th in (1,2,2.5):
    Oh2=mp.mpf('0.12')*(f/mp.mpf('9e11'))**(mp.mpf(7)/6)*th**2
    print(f"theta_i={th}: Omega_a h^2 ~ {F(Oh2):.2e} -> fraction {F(Oh2/mp.mpf('0.12')):.2e} (harmonic, no anharmonic factor)")
# 4 scale coincidences
rhoL4=mp.mpf('2.25e-3')  # meV, (rho_Lambda)^(1/4) approx
print("dark-energy scale ~2.25 meV -> length",hc/rhoL4/1000,"(um x1000?)")
print("hc/2.25meV um =",hc/mp.mpf('2.25'))
print("single-sector m_a =",mp.sqrt(chi)/f*1e12,"meV; ratio to DE scale",mp.sqrt(chi)/f*1e12/2.25)
# 5 everpresent-Lambda magnitude: Lambda ~ 1/sqrt(V4) in Planck units, V4 ~ H0^-4
H0=mp.mpf('1.44e-42') # GeV
lp=1/mp.mpf('1.22e19') # Planck length in GeV^-1
V4=(1/H0)**4; N=V4/lp**4
print("N events in Hubble 4-volume ~",N,"; 1/sqrt(N) ~",1/mp.sqrt(N),"; observed rho_L/M_pl^4 ~", mp.mpf('2.5e-47')/mp.mpf('1.22e19')**4)
# 6 one-loop gauge running: does the 60 TeV d-type carrier help unification?
import math
MZ=91.19; a0={1:59.0,2:29.57,3:8.47}  # GUT-normalized inverse couplings at MZ
bSM={1:41/10,2:-19/6,3:-7}
def inv(i,mu,extra=None):
    t=math.log(mu/MZ); v=a0[i]-bSM[i]/(2*math.pi)*t
    if extra:
        for (Mth,db) in extra:
            if mu>Mth: v-=db[i]/(2*math.pi)*math.log(mu/Mth)
    return v
def report(name,extra):
    # find mu where a1=a2, and spread at that point
    lo,hi=3,19
    for _ in range(200):
        mid=(lo+hi)/2; mu=10**mid
        if inv(1,mu,extra)-inv(2,mu,extra)>0: lo=mid
        else: hi=mid
    mu=10**lo; print(f"{name}: a1=a2 at 10^{lo:.2f} GeV, a1^-1={inv(1,mu,extra):.2f}, a3^-1={inv(3,mu,extra):.2f}, mismatch {inv(3,mu,extra)-inv(1,mu,extra):+.2f}")
report("SM",None)
dQ={1:4/15,2:0,3:2/3}
report("SM + Dirac (3,1,-1/3) at 60 TeV",[(6e4,dQ)])
d5={1:4/15+2/5,2:2/3,3:2/3}  # full 5+5bar Dirac: add (1,2,-1/2) Dirac: db2=2/3, db1=(4/3)(3/5)(1/4)(2)=2/5
report("SM + full Dirac 5 at 60 TeV",[(6e4,d5)])
dL={1:2/5,2:2/3,3:0}
report("SM + Dirac doublet (1,2,-1/2) only at 60 TeV",[(6e4,dL)])
# E/N for complete 5: Q (3,1,-1/3) + L (1,2,-1/2); N=1/2, E = 3*(1/9) + 2*(1/4) =1/3+1/2 = 5/6 ; E/N = 5/3 ? check standard: KSVZ with 5+5bar -> E/N=8/3? compute both charges conventions
E=3*(1/3)**2+(0**2+1**2); N=0.5  # electric charges: triplet -1/3 (x3 colors), doublet 0 and -1
print("E/N for one Dirac 5:",E/N," g_agamma =",float((1/137.036)/(2*mp.pi*f)*abs(E/N-1.92)))
