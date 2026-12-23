"""Agent B replay of LAW-0441 (#936). Own code."""
from math import pi, sqrt, log, exp
print("== 1. trace coupling alpha -> PPN gamma = alpha/(1-alpha)")
for a,tag in ((1/3,"multinomial counting (A)"),(1/2,"silent trace = Fierz-Pauli massless")):
    g=a/(1-a); print("   alpha %.4f %-36s gamma %.4f, light bending (1+gamma)/2 = %.4f of GR, Cassini z %.0f"%(a,tag,g,(1+g)/2,(g-1.000021)/2.3e-5))
print("   alpha = 1/3 is the massive Fierz-Pauli trace coefficient: bending 3/4 of GR, the van Dam-Veltman-Zakharov value")
print("== 2. memory constants")
C=6**1.5/(4*pi); b=C/(2*sqrt(2))
print("   C = 6^(3/2)/(4 pi) = %.10f (A: 1.1695452019); b = C cos(pi/4)/2 = %.9f (A: 0.413496672)"%(C,b))
lp=1.616255e-35; c=299792458.0; hbar=6.582119569e-16; Mpc=3.0856775814913673e22
a=sqrt(4*log(3))*lp; h=a/(c*sqrt(6))
print("   grain a = sqrt(4 ln 3) l_P = %.6e m (A: 3.388146e-35); step h = %.6e s (A: 4.613874e-44)"%(a,h))
X=lambda D,f: b*(D*Mpc/c)*(2*pi*f)**1.5*sqrt(h)
print("== 3. X = b (D/c) omega^(3/2) sqrt(h); amplitude exp(-X)")
for f,lossA in ((30,"0.94%"),(100,"5.60%"),(300,"25.86%"),(1000,"83.82%")):
    x=X(400,f); print("   400 Mpc, %4d Hz: X %.6f, loss %.2f%% (A: %s)"%(f,x,100*(1-exp(-x)),lossA))
w=2*pi*100; x=X(400,100); A25=2*x/((w/c)*400*Mpc*sqrt(hbar*w))
print("   GWTC-4 coefficient A_2.5 = 2X/(kD sqrt(hbar omega)) = %.4e eV^-1/2 (A: 6.9239e-15); / 1.5e-15 = %.3f (A: 4.616)"%(A25,A25/1.5e-15))
print("== 4. if photons shared the same memory")
for D,f,tag in ((1,5e14,"optical light, 1 Mpc"),(400,1e9,"1 GHz radio, 400 Mpc")):
    print("   %-22s X = %.3e"%(tag,X(D,f)))
print("   so the memory must act on gravitational stress only, or light from distant galaxies would never arrive")
