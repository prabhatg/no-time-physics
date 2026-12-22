# Agent B pre-checks of the three candidate lines proposed in LAW-0400 (#846).
import math
c=299792458.0; Mpc=3.0856775814913673e22
print("== Option 2: emergent distance, A = g_dagger R_Lambda / c^2 versus 1/(2 pi)")
gd,gs,gy=1.20e-10,0.02e-10,0.24e-10           # McGaugh, Lelli, Schombert 2016 (arXiv 1609.05917)
for name,H0,OL in (("Planck 2018",67.36,0.6847),("SH0ES-like H0",73.0,0.6847)):
    H=H0*1e3/Mpc; RL=c/(H*math.sqrt(OL))
    A=gd*RL/c**2; g_pred=c**2/(2*math.pi*RL)
    sig=math.hypot(gs,gy)
    print("%-14s R_Lambda %.3e m  A %.4f (1/2pi = %.4f)  predicted g %.3e  pull %.2f sigma (stat+sys)  ratio %.3f"%(name,RL,A,1/(2*math.pi),g_pred,(gd-g_pred)/sig,gd/g_pred))
print("   Milgrom's coincidence with the Hubble radius instead: c H0/(2 pi) = %.3e (Planck H0)"%(c*67.36e3/Mpc/(2*math.pi)))
print("== Option 3: residual flavour symmetry versus the post-JUNO global fit")
s12g,ds=0.3085,0.0073                               # global fit after first JUNO results (arXiv 2511.21650)
for s13 in (0.0218,0.0220,0.0222):
    tm2=1/(3*(1-s13)); tm1=(1-3*s13)/(3*(1-s13))
    print("s13^2 %.4f  TM2 %.4f pull %+.2f sigma   TM1 %.4f pull %+.2f sigma"%(s13,tm2,(tm2-s12g)/ds,tm1,(tm1-s12g)/ds))
print("== Option 1: asymptotic safety, UV relation y_t^2 - y_b^2 = g_Y^2/3 (Eichhorn-Held 2018)")
print("   published claim: top pole mass in the right range within truncation error; this option replicates it with frozen matching")
