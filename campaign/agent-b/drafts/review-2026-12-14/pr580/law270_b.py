# Agent B checks for LAW-0270 (#580)
import numpy as np, mpmath as mp
rng=np.random.default_rng(270)
W='/home/claude/scratch/w580/campaign/agent-a/studies/LAW-0270/waves/'
print("1. trace inequality rho(rho-3p) >= (m n)^2: random mass-shell mixtures + extra nonneg-trace component")
worst=np.inf
for _ in range(20000):
    k=rng.exponential(rng.uniform(.1,20),size=rng.integers(1,30)); w=rng.exponential(1,size=k.size)
    E=np.sqrt(1+k**2); rho=(w*E).sum(); tr=(w/E).sum(); n=w.sum()   # m=1, rho-3p = sum w m^2/E
    ro=rng.exponential(1)*rng.integers(0,2); to=ro*rng.uniform(0,1)  # other: rho_o>=0, 0<=trace_o<=rho_o
    worst=min(worst,(rho+ro)*(tr+to)/n**2)
print("   min ratio LHS/RHS =",worst)
print("2. comparison ODE closed form and A's thresholds (mpmath)")
mp.mp.dps=30
g=mp.mpf('.0091'); x=mp.mpf(84)**2-1
def minshift(J): return mp.log(1+3*J**2/(4*g)*(1-mp.e**(-g*x/2)))/6
g0=mp.mpf('106.75'); A=mp.mpf(43)/7*(mp.mpf('10.75')/g0)**(mp.mpf(1)/3); b=mp.mpf(3)/4*(g0/(g0+1))**(mp.mpf(4)/3)
ZV=b*A/(A+mp.mpf('.226')*b); rec=-mp.log(ZV)/4
print("   ZV >",ZV," recoverable e-fold",rec)
Jmax=mp.findroot(lambda J: minshift(J)-rec-mp.mpf('.1874414'),.2)
print("   J_max (weak, gamma=.0091) =",Jmax)
def Zlight(B): B=mp.mpf(B); return (B/g0)**(mp.mpf(1)/3)*(B/(B+1))**(mp.mpf(4)/3)
for B in [50,60,80,106.75]:
    Z=Zlight(B); ZVb=Z*A/(A+mp.mpf('.226')*Z)
    r=-mp.log(ZVb)/4; Jm=mp.findroot(lambda J: minshift(J)-r-mp.mpf('.1874414'),.2)
    print("   B=%6.2f  Jmax=%.5f  min s at J=.2136: %.5f"%(B,Jm,minshift(mp.mpf('.2136'))-r))
print("   min s at final J=.22104009, B=106.75:", minshift(mp.mpf('.22104009'))+mp.log(Zlight(106.75)*A/(A+mp.mpf('.226')*Zlight(106.75)))/4)
print("   a at rho=1e-8 G^4 from S>=1:", (mp.mpf('.5')/mp.mpf('1e-8'))**.25)
print("3. how fast does the lattice's own radial count fall?")
d=np.vstack([np.loadtxt(W+'fine.num'),np.loadtxt(W+'late.num')[1:]])
s,J=d[:,0],d[:,2]
p=np.polyfit(s,np.log(J),1); r1=-p[0]
Hi_over_m=6.33548e-11/np.sqrt(2)
print("   J(480)=%.4f J(4800)=%.4f  mean log drain %.3e per 1/m = %.3e H_i  (A's ceiling .0091 H_i; ratio %.2e)"%(J[0],J[-1],r1,r1/Hi_over_m,r1/Hi_over_m/.0091))
for a_,b_ in [(480,1600),(1600,3200),(3200,4800)]:
    m=(s>=a_)&(s<=b_); q=np.polyfit(s[m],np.log(J[m]),1)
    print("   window %d-%d drain %.3e /m = %.3e H_i"%(a_,b_,-q[0],-q[0]/Hi_over_m))
# fit J = Jinf + c s^-p
from scipy.optimize import curve_fit
f=lambda s,Ji,c,pp: Ji+c*s**(-pp)
popt,pcov=curve_fit(f,s,J,p0=[.2,1,.5],maxfev=20000)
print("   fit J=Jinf+c s^-p: Jinf=%.4f +- %.4f, p=%.3f +- %.3f"%(popt[0],np.sqrt(pcov[0,0]),popt[2],np.sqrt(pcov[2,2])))
print("   e-folds of radial number per Hubble time at the mean drain: %.2e"%(r1/Hi_over_m))
print("4. stimulated sigma<->theta theta: occupations in fine4800.dat")
D=np.loadtxt(W+'fine4800.dat'); k,Ra,Rr,g_=D.T
rho_m4=.5*(1.5115e9/9059.32)**2/32   # rho_i/m^4 at half density, G^4=m^2 f^2/32
Vol=32.0**3
def occ(R,om): 
    with np.errstate(divide='ignore',invalid='ignore'): return R*rho_m4*Vol/(g_*om)
na=occ(Ra,k); ns=occ(Rr,np.sqrt(1+k**2))
sel=(k>.45)&(k<.55); na_half=(na[sel]*g_[sel]).sum()/g_[sel].sum()
sel0=(k>0)&(k<.2); ns0=(ns[sel0]*g_[sel0]).sum()/g_[sel0].sum()
print("   rho_i/m^4=%.3e; angular n at k~m/2: %.3e; radial n at k<.2m: %.3e; ratio n_sigma/(n_theta/2)=%.3f"%(rho_m4,na_half,ns0,ns0/(na_half/2)))
G=.006367*6.33548e-11
print("   vacuum width/m %.3e; Bose-enhanced gross rate (1+2n)Gamma = %.3e /m (= %.2e H_i)"%(G,G*(1+2*na_half),G*(1+2*na_half)/Hi_over_m))
print("   relaxation time to sigma<->theta theta balance ~ %.0f /m (lattice run 4800)"%(1/(G*(1+2*na_half))))
print("5. dark matter: L as a 1.1 TeV Higgsino-like Dirac doublet")
v=174.0
for Lam in [1.5115e9,1e9,1.5e8]:
    print("   Majorana splitting v^2/Lambda at Lambda=%.2e GeV: %.1f keV"%(Lam,v**2/Lam*1e6))
