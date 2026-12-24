# B: independent check of LAW-0476 phase.md numbers and what sets them
from math import pi, sqrt
c=299792458.0; hb=1.054571817e-34; mu0=1.25663706212e-6; mup=1.41060679736e-26
gA=1.2754; k=gA/2
def product(beta,q,rho): return beta*hb**2*k**2*q**2/(rho*mu0*mup**2)
rho=1000.0; s=2000.0; f=1e4; q=2*pi*f/s
P=product(0.25,q,rho)
print("k_p",k,"q",q,"product",P,"floor sqrt",sqrt(P))
print("A's 4.46276e-12 reproduced to", abs(P/4.46276e-12-1))
# the floor is set by supplied choices: beta=(v/c)^2, q (drive frequency / sound speed), rho
for vc in (0.5,0.1,0.01):
    for ff in (1e3,1e4,1e6):
        qq=2*pi*ff/s; PP=product(vc**2,qq,rho)
        print(f"v/c {vc:5} f {ff:8.0f} Hz  product {PP:.3e}  floor {sqrt(PP)*1e6:.4g} ppm")
# dispersion identity: (s^2-y)(v^2-y)=delta v^2 y, roots positive, product s^2 v^2
v=c/2
for d in (1e-9,1e-6,1e-3):
    b=-(s*s+v*v+d*v*v); cc=s*s*v*v
    y1=(-b-sqrt(b*b-4*cc))/2; y2=cc/y1
    print("delta",d,"slow root rel",(s*s-y1)/(s*s),"recovered delta",(s*s-y1)*(1-y1/v**2)/y1,"root product ok",abs(y1*y2/(s*s*v*v)-1)<1e-12)
# ordinary rival: density-dependent shielding gives a compression-only, field-proportional shift
K=rho*s*s; strain=(2*pi*f/s)*980.665/(2*pi*f)**2; pk=K*strain
target=0.664e-6
for B0 in (0.1,1.0,10.0):
    nu=42.577478e6*B0
    print(f"B0 {B0} T: pressure amplitude {pk:.4g} Pa; shielding coefficient that equals the target {target/(pk*nu):.3e} per Pa")
