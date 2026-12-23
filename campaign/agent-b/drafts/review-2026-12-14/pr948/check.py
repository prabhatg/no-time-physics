"""Agent B replay of LAW-0447 (#948). Own code. DESI DR2 mean and covariance copied from A's PR (data/)."""
import sys, numpy as np
from math import pi, sin, cos
from scipy.integrate import quad
from scipy.optimize import minimize
print("== 1. survival per update |lambda_m|^2 = 1 - (1 - 4m^2/n^2) sin^2 theta, n = 4; over one wavelength of N hops, theta = 2 pi / N")
for N,a1,a0 in ((8,0.02328306437,0.00390625),(32,0.395843488,0.28888974),(128,0.7934680115,0.734511902),(512,0.9438103097,0.9257896594)):
    th=2*pi/N; s=sin(th)**2
    h1=(1-0.75*s)**N; h0=(1-s)**N
    print("   N=%4d: helicity 1 %.6f (A %.6f), helicity 0 %.6f (A %.6f), helicity 2 1.000000"%(N,h1,a1,h0,a0))
print("   loss per wavelength falls like 1/N, so at physical wavelengths the unwanted modes survive")
print("== 2. wall energy rho ~ a^-1 -> w = -1 + 1/3 = %.4f"%(-1+1/3))
d=sys.argv[1] if len(sys.argv)>1 else "data"
z=np.loadtxt(d+"/desi_mean.txt",usecols=0); y=np.loadtxt(d+"/desi_mean.txt",usecols=1)
kind=np.loadtxt(d+"/desi_mean.txt",usecols=2,dtype=str); C=np.loadtxt(d+"/desi_cov.txt"); Ci=np.linalg.inv(C)
def model(p,w):
    Om,A=p   # A = c/(H0 r_d)
    E=lambda zz: (Om*(1+zz)**3+(1-Om)*(1+zz)**(3*(1+w)))**0.5
    out=[]
    for zz,k in zip(z,kind):
        DM=A*quad(lambda x:1/E(x),0,zz)[0]; DH=A/E(zz)
        out.append(DM if k=="DM_over_rs" else DH if k=="DH_over_rs" else (zz*DM*DM*DH)**(1/3))
    return np.array(out)
chi=lambda p,w: (lambda r: r@Ci@r)(y-model(p,w))
print("== 3. DESI DR2 BAO alone, flat, two free parameters (Omega_m, c/(H0 r_d)), own fit")
res={}
for w in (-1.0,-2/3):
    best=min((minimize(lambda p: chi(p,w),x0,method="Nelder-Mead",options={"xatol":1e-6,"fatol":1e-6}) for x0 in ([0.3,29.5],[0.36,28.5])),key=lambda r:r.fun)
    Om,A=best.x; H0=299792.458/(A*147.09)
    res[w]=best.fun
    print("   w=%+.4f: chi2 %.3f, Omega_m %.4f, H0 %.2f km/s/Mpc if r_d = 147.09 Mpc"%(w,best.fun,Om,H0))
print("   BAO-only chi2 difference (walls minus LambdaCDM): %.2f with equal parameter counts"%(res[-2/3]-res[-1.0]))
print("   A's combined DESI+Planck+Pantheon+: chi2 1422.11 vs 1668.35, ln BF 123.22 for LambdaCDM")
