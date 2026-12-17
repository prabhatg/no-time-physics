# Agent B checks for LAW-0265 (#569). Numerical unless stated.
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps=30
M=mp.mpf('2.435e18'); mp_=mp.mpf('0.938272'); f2=M*mp_; f=mp.sqrt(f2); beta=1/mp.sqrt(6)
kappa=mp.mpf('4.3293e-20'); mh=125; v=246
D=mp.mpf(mh)**2*v**2/8; zeta=kappa*f2/(mp.mpf(mh)**2/2)
SY=4*beta*D*zeta*(2+zeta)/M; mHX2=4*D*zeta*(1+zeta)/f2
print("D = %.4e GeV^4 ; zeta = %.4e (A: 1.266e-5) ; kappa f^2 = %.4f GeV^2"%(D,zeta,kappa*f2))
print("S_Y = %.4e GeV^3 (parent slope 2.0071e-15) ; Delta V = -D zeta(2+zeta) = %.2f GeV^4 (A: -2992.89)"%(SY,-D*zeta*(2+zeta)))
print("relation beta m_p mHX2 (2+zeta) - S_Y(1+zeta) = %.3e (relative %.1e)"%(beta*mp_*mHX2*(2+zeta)-SY*(1+zeta),(beta*mp_*mHX2*(2+zeta)-SY*(1+zeta))/SY))
# radiative Higgs mass-parameter change between Phi=0 and Phi=f from the y N L H loop, dimension estimate 2 y^2 m_L^2/16pi^2
B0=16*mp.pi**2
for y,N in ((mp.mpf('0.02549897756'),1e4),(mp.mpf('0.004308'),1250)):
    d=2*y**2*1100**2/B0
    print("y=%.4f N=%g: 2y^2 m_L^2/16pi^2 = %.3f GeV^2 = %.0f x fitted kappa f^2"%(y,N,d,d/(kappa*f2)))
# strong-CP: required matter vacuum at origin vs late bound |J|<3.21e-6
print("|Delta V|/|J|max = %.2e"%(D*zeta*(2+zeta)/mp.mpf('3.21e-6')))
# Dashen boundary for D, Q x4 at 150 TeV, U x2 at 1800 TeV (exact rationals)
for mD in (30,36,45):
    lhs=Fr(1,mD); rhs=Fr(4,150)+Fr(2,1800)
    print("D=%d TeV: 1/m_D=%s vs others %s -> %s"%(mD,lhs,rhs,"preserved" if lhs>rhs else ("critical" if lhs==rhs else "broken")))
# arrival angle and axion misalignment with the usual anharmonic factor F=[ln(e/(1-th^2/pi^2))]^(7/6)
th=mp.mpf('1.56412'); print("pi/2 - theta = %.5f rad"%(mp.pi/2-th))
F=lambda t:(mp.log(mp.e/(1-t**2/mp.pi**2)))**(mp.mpf(7)/6)
r=(th**2*F(th))/(1*F(1))
print("misalignment ratio vs theta=1 rad: %.3f -> %.2e of dark matter if .000575 at 1 rad"%(r,r*mp.mpf('0.000575')))
