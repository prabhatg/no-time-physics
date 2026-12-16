# Agent B: (1) independent derivation of the unscreened gamma from the mode weights of the star;
# (2) new result: the "two windows" for the graviton mass once the epoch requirement (m ~ 2-20 H)
#     is combined with short-range gravity tests.
from fractions import Fraction as F
import math
p=F(86543123993,10**13); r=1-2*p
# leaf-L coupling weights to normalized modes, kinetic matrix diag(p,r,p)
W0=F(1)                 # massless (1,1,1), norm p+r+p=1
Wa=1/(2*p)              # antisymmetric (1,0,-1), mass^2 = 1 (units s)
Ws=r/(2*p)              # symmetric (1,-2p/r,1), mass^2 = 1/r
assert W0+Wa+Ws==1/p
a=W0+Wa+Ws              # lensing form factor, all modes light (r << 1/m)
b=-F(1,2)*W0-F(1,3)*(Wa+Ws)
gamma=a/(a+b)-1
print("unscreened gamma = %.5f  (A: 0.50325)"%float(gamma))
short=float(a+b); long_=float(W0-F(1,2)*W0)
print("slow-motion strength short/long range = %.2f/%.2f = %.1f"%(short,long_,short/long_))
# (2) windows. hbar*c in eV*m
hc=1.973269804e-7
lab=4.0e-5      # inverse-square-law tests: no strong Yukawa beyond ~40 micrometres (alpha~1 bound; larger alpha is tighter)
m_min=hc/lab
print("Yukawa window: m > %.1e eV (range < 40 um)"%m_min)
Mpl=1.22091e28  # eV
def H_of_T(T,gs): return 1.66*math.sqrt(gs)*T*T/Mpl
for name,T,gs in (("BBN, T=1 MeV",1e6,10.75),("recombination, T=0.26 eV",0.26,3.36),("electroweak, T=100 GeV",1e11,106.75)):
    H=H_of_T(T,gs)
    print("%-26s H=%.2e eV; peak needs m ~ 2H..20H = %.1e..%.1e eV; range 1/m ~ %.1e m"%(name,H,2*H,20*H,hc/(10*H)))
# temperature where H = m/10 for m = m_min
T=math.sqrt(m_min/10*Mpl/(1.66*math.sqrt(106.75)))
print("Yukawa window puts the peak at T ~ %.0f GeV"%(T/1e9))
H0=1.44e-33
rs=2953.25/float(p)   # Sun's Schwarzschild radius seen by the leaf (G/p)
for m in (H0,10*H0):
    rv=(rs*(hc/m)**2)**(1/3)
    print("Vainshtein window m=%.1e eV: r_V(Sun) ~ (r_s L^2)^(1/3) = %.1e m = %.1e AU"%(m,rv,rv/1.496e11))
