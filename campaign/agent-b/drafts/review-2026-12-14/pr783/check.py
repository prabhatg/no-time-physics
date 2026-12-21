import mpmath as mp, numpy as np
mp.mp.dps=25
print("1. Growing root vs LAW-0362: A's Laplace root 0.37559833144084+5.05223865397196i;")
print("   B's LAW-0362 check gave frequency 5.05224 -/+ 0.375598i per L from the zero -25.38404131+3.795224817i.")
z0=mp.mpc('-25.3840413101','3.79522481694'); w=mp.sqrt(-z0)
print("   sqrt(-z0) =",mp.nstr(w,12),"-> same growth rate and frequency: the instability is the LAW-0362 zero pair.")
print("2. Frame-dragging relation: 16K^2/(24 sqrt6/(5 pi)) with K=0.766271975028 =",mp.nstr(16*mp.mpf('0.766271975028')**2/(24*mp.sqrt(6)/(5*mp.pi)),12),"(A 2.510260992)")
a0=lambda r: 12*mp.sqrt(6)/(5*mp.pi*mp.sqrt(r))
print("   gamma-1 = 2 a0 at rho=2^32:",mp.nstr(2*a0(mp.mpf(2)**32)*1e6,8),"ppm (A 57.1102570555)")
lr=np.array([32,36,44,48,56,72,76,80]); al=np.array([94507.3772385,47570.0550707,11952.7456086,5981.43074336,1496.30787374,93.5378205486,46.7692199974,23.3846874305])
sl=np.polyfit(lr*np.log(2),np.log(al),1)[0]
print("3. alpha1 scaling: fitted exponent d log alpha1 / d log rho = %.4f (rho^-1/4 is -0.25)"%sl)
for bound in (62,43):
    lrho=80+4*np.log2(23.3846874305/bound)
    print("   |alpha1| < %d ppm needs log2 rho > %.2f, i.e. rho^(1/4) > %.3g"%(bound,lrho,2**(lrho/4)))
print("   If rho is the density in smoothing units (as in LAW-0369), rho^(1/4) = l_k/l, so LAGEOS gives l_k/l > ~5e5.")
print("   At LAW-0347's l_k range (4e-26 to 2e-18 m) with l = l_P = 1.616e-35 m: l_k/l = %.2g to %.2g -> alpha1 ~ %.2g to %.2g ppm"%(4e-26/1.616e-35,2e-18/1.616e-35,23.38*2**20/(4e-26/1.616e-35),23.38*2**20/(2e-18/1.616e-35)))
print("4. With Cassini 2-sigma gamma-1 < 6.7e-5 and the 2.510 relation: |1-D| < %.4f (Gravity Probe B measures D to about 19%%)"%(np.sqrt(2.510261*6.7e-5)))
