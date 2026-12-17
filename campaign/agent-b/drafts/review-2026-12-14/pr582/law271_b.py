# Agent B checks for LAW-0271 (#582)
import numpy as np, mpmath as mp
from scipy.optimize import curve_fit
W='/home/claude/scratch/w582/campaign/agent-a/studies/LAW-0271/long/'
Hi_m=6.33548e-11/np.sqrt(2)
print("1. long runs: plateau fits J = Jinf + c s^-p on the 56^3 mL=32 runs")
f=lambda s,Ji,c,p: Ji+c*s**(-p)
for tag in ['finer','second']:
    d=np.loadtxt(W+tag+'.data'); s,J,UV=d[:,0],d[:,3],d[:,2]
    print("   %s: J(20000)=%.5f, min J=%.5f, max UV=%.4f"%(tag,J[-1],J[s>2000].min(),UV.max()))
    for lo in [2400,6000,10000]:
        m=s>=lo
        try:
            po,pc=curve_fit(f,s[m],J[m],p0=[.17,1,.5],maxfev=50000); e=np.sqrt(np.diag(pc))
            print("     from %5d: Jinf=%.4f +- %.4f, p=%.2f"%(lo,po[0],e[0],po[2]))
        except Exception as ex: print("     from",lo,"fit failed",ex)
    for a,b in [(10000,15000),(15000,20000)]:
        m=(s>=a)&(s<=b); q=np.polyfit(s[m],np.log(J[m]),1)
        print("     drain %d-%d: %.3e /m = %.3e H_i"%(a,b,-q[0],-q[0]/Hi_m))
print("2. radial width versus B's Bose-enhanced estimate from the #581 review")
print("   B estimate (1+2n)Gamma = 1.83e-3 m; A fitted decay .00268 m at 4800, range .00161-.00361 m: same order")
print("3. neutral and charged gaps of the order-generated singlet")
mp.mp.dps=30
m=mp.mpf(1100); N=mp.mpf('9059.320649'); v=mp.mpf(246); y=mp.mpf('.02549897756')
U=y**2*v**2/2; d=(mp.sqrt((N-m)**2+4*U)-(N-m))/2
print("   U=%s GeV^2, neutral gap %.4f MeV, charged gap 343.18+gap = %.2f MeV"%(mp.nstr(U,8),d*1e3,343.18+float(d)*1e3))
for nuc,MN,vkms in [('Xe-136',126.6,800),('Xe-136',126.6,900),('W-184',171.2,800),('Fe-56',52.1,1650)]:
    mu=float(m)*MN/(float(m)+MN); vv=vkms/2.998e5
    print("   inelastic closure %s at %d km/s: %.1f keV"%(nuc,vkms,mu*vv**2/2*1e6))
print("4. Higgs response contrast")
T=y**2; B=T*(m**2+N**2+m*N)/(8*mp.pi**2); c=B*mp.log(2)/2
print("   B=%.2f GeV^2, contrast B ln2/2 = %.3f GeV^2"%(B,c))
mu2=mp.mpf(125.25)**2/2
print("   compare with the SM Higgs mass parameter m_h^2/2 = %.0f GeV^2: contrast is %.1f%%, B is %.1f%%"%(mu2,100*c/mu2,100*B/mu2))
print("   compare with LAW-0266 tree portal kappa0 f^2 = .0989 GeV^2: contrast is %.0f times"%(c/mp.mpf('.0989117643')))
print("5. singlet vacuum term against the LAW-0266 cold-pole budget P=3.85012e19 GeV^4")
for lab,val in [("N^4/(32 pi^2)",N**4/(32*mp.pi**2)),("2 N^4/(16 pi^2) (Majorana, d=2)",2*N**4/(16*mp.pi**2))]:
    print("   %s = %.3e GeV^4, ratio to P %.2e"%(lab,val,val/mp.mpf('3.85012e19')))
print("6. Higgs-exchange scattering of the light state (rough)")
g=2*d/v   # d(light mass)/dv ~ -2 delta/v
mn=.939; mun=float(m)*mn/(float(m)+mn); fN=.3
sig=(mun**2/np.pi)*(float(g)*fN*mn/(246*125.25**2))**2*0.3894e-27
print("   g_hXX ~ %.2e, sigma_SI ~ %.1e cm^2 (far below LZ; loop-level electroweak scattering dominates)"%(g,sig))
print("7. charged partner decay length (rough, pion mode scaling from Higgsino cτ≈6.6 mm at 341 MeV)")
for D in [343.18,345.65]:
    print("   gap %.2f MeV: c tau ~ %.1f mm"%(D,6.6*(341/D)**3*np.sqrt((341**2-139.57**2)/(D**2-139.57**2))))
