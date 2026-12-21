"""Agent B checks for LAW-0395 (#836). Independent code; numpy, mpmath."""
import numpy as np, mpmath as mp
p=np.array([3,2,1])/6
H=lambda x: -float((x*np.log(x)).sum())
# 1. first law on the active regions: q = p + t v
for j in (1,2):
    v=np.zeros(3); v[0]=-1; v[j]=1
    for t in (1e-2,1e-5):
        q=p+t*v; dS=H(q)-H(p); dK=-float(((q-p)*np.log(p)).sum()); D=float((q*np.log(q/p)).sum())
        print('1 v=e%d-e0 t=%g: dS %.10e dK %.10e dK-dS %.3e D(q||p) %.3e'%(j,t,dS,dK,dK-dS,D))
# 2. modular frequencies from K = -log p
K=-np.log(p); w=sorted(set(np.round([abs(a-b) for a in K for b in K if a!=b],12)))
print('2 modular gaps',w,'ratio ln3/ln(3/2) = %s'%mp.nstr(mp.log(3)/mp.log(mp.mpf(3)/2),11))
# 3. the ratio depends only on the chosen Schmidt spectrum: another tilt
for pp in ((4,2,1),(5,3,1)):
    pp=np.array(pp)/sum(pp); KK=-np.log(pp); g=sorted({round(abs(a-b),12) for a in KK for b in KK if a!=b})
    print('3 spectrum %s: gaps %s ratio %.6f'%(np.round(pp,4),g,g[-1]/g[0]))
# 4. evidence and chi2 bookkeeping for the joint cosmology
for lab,chi in (('c=1',1582.97),('c free',1480.14)):
    print('4 %s: delta chi2 vs LCDM %.2f'%(lab,chi-1422.11))
