# Agent B rough independent cross-check of the LAW-0404 (#855) power gate, using A's transcription of the RC100 table.
# Crude model: half the baryonic mass inside r_e, spherical g_bar = G M/2 / r_e^2, RAR interpolation, g_dagger(0)=1.2e-10,
# H(z)-tied g_dagger(z) versus constant. Per-galaxy log-speed error from e_vc/vc plus the baryonic-mass error.
import csv, math
from scipy.stats import norm
G=6.674e-11; Msun=1.989e30; kpc=3.0857e19; gd0=1.2e-10; Om=0.315
H=lambda z: math.sqrt(Om*(1+z)**3+1-Om)
F=lambda gb,gd: gb/(1-math.exp(-math.sqrt(gb/gd)))
rows=list(csv.DictReader(open('z/LAW-0404/rc100.tsv'),delimiter='\t'))
d=[];s=[];y=[]
for r in rows:
    M=10**float(r['logbar'])*Msun; re=float(r['re_kpc'])*kpc; z=float(r['z'])
    gb=G*0.5*M/re**2; y.append(gb/gd0)
    diff=0.5*math.log(F(gb,gd0*H(z))/F(gb,gd0))
    # mass error moves log v by about 0.5*ln10*e_logbar in the Newtonian regime
    sig=math.hypot(float(r['e_vc'])/float(r['vc_kms']),0.5*math.log(10)*float(r['e_logbar']))
    d.append(diff); s.append(sig)
y.sort(); d2=sorted(d)
n=len(d); print("galaxies",n,"  median g_bar/g_dagger(0) at r_e %.2f (10%%: %.2f, 90%%: %.2f)"%(y[n//2],y[n//10],y[9*n//10]))
print("median predicted log-speed difference %.4f (A's sample median 9.08%% in its own radii)"%d2[n//2])
# optimal stacked test with independent errors (optimistic: no shared calibration)
snr=math.sqrt(sum((a/b)**2 for a,b in zip(d,s)))
print("stacked signal-to-noise, independent errors: %.2f -> power %.1f%%"%(snr,100*(norm.cdf(snr-1.96)+norm.cdf(-snr-1.96))))
# with a shared 0.1 dex mass calibration offset common to all galaxies
sh=0.5*math.log(10)*0.10
w=[a/b**2 for a,b in zip(d,s)]; num=sum(wi*a for wi,a in zip(w,d)); var=sum(wi**2*b**2 for wi,b in zip(w,s))+ (sh*sum(w))**2
snr2=num/math.sqrt(var); print("with a shared .10 dex mass calibration: %.2f -> power %.1f%%"%(snr2,100*(norm.cdf(snr2-1.96)+norm.cdf(-snr2-1.96))))
