# Agent B independent checks for LAW-0260 (#558)
import mpmath as mp
mp.mp.dps=30
hc=197.32698  # MeV fm -> meV*um: lambda_um = 197.327/m_meV
M=2.435e18; mp_=0.93827
f=mp.sqrt(M*mp_); print("f =",f)
# 1 torsion table, log-log interpolation
tab=[(35,1.45,1.77),(40,.877,1.06),(45,.585,.699),(50,.419,.494),(56,.300,.350),(63,.218,.251)]
def interp(lam,col):
    for (a,*ya),(b,*yb) in zip(tab,tab[1:]):
        if a<=lam<=b:
            t=(mp.log(lam)-mp.log(a))/(mp.log(b)-mp.log(a))
            return mp.e**(mp.log(ya[col])+t*(mp.log(yb[col])-mp.log(ya[col])))
def cross(val,col):
    return mp.findroot(lambda L: interp(L,col)-val,(35.1,62.9),solver='bisect')
print("abs |alpha|=1 crossing (paper says 38.6):",cross(1,0))
print("abs 1/3 crossing:",cross(mp.mpf(1)/3,0),"positive:",cross(mp.mpf(1)/3,1))
u=75.5
for n in (1,2):
    m=mp.sqrt(n)*u**2/1000/(f/1e9); lam=hc/m
    print(f"n={n}: m={m} meV lam={lam} um abs limit={interp(lam,0)} gap={3*interp(lam,0)} pos gap={3*interp(lam,1)}")
# my old rough extrapolation (conceded)
print("old rough log-linear 1/3 crossing from (37,1.177),(39.465,.923):",
      37+(mp.log(1.177)-mp.log(1/3.))/(mp.log(1.177)-mp.log(.923))*(39.465-37))
# 2 photon coupling, d-type KSVZ
alpha=1/137.035999
for EN in (0,mp.mpf(2)/3):
    g=alpha/(2*mp.pi*f)*abs(EN-1.92); print("E/N",EN,"g_agamma",g,"CAST gap",5.8e-11/g)
# 3 integral and leak prefactor
I=mp.quad(lambda x:x**4*mp.besselk(2,x),[0,mp.inf]); print("int x^4K2 =",I," 15pi/2=",15*mp.pi/2," 225/(2pi^3)=",225/(2*mp.pi**3))
# 4 thermal axion floor and A's two totals
base=mp.mpf(4)/7*(10.75/106.75)**(mp.mpf(4)/3); print("standard thermal axion dN (dec. above EW) =",base)
for Ta,Tp,tot in ((1.07036,.23803,.05905),(1.09487,.24675,.06608)):
    ax=base*Ta**4; mir=7.44720*Tp**4
    print(f"Ta/T={Ta}: axion {ax}, mirror {mir}, sum {ax+mir} (A {tot})")
print("7.4472 check = (8/7)(11/4)^(4/3)*(106.75/10.75)^(4/3)*(43/7... ) ->",
      (mp.mpf(8)/7)*(mp.mpf(11)/4)**(mp.mpf(4)/3)*(1)*(mp.mpf(10.75)/10.75))
# 5 absorption kinematics: thermal quark energy needed sigma+d->Q
for Q in (60e3,65e3,90e3):
    m=9059.; El=m*((Q/m)**2-1)/2; print(f"Q={Q/1e3} TeV: E_d needed={El/1e3:.1f} TeV")
# 6 Lean max and rate cap
w=mp.mpf(3)/5; print("w^3(1-w)^2 max=",w**3*(1-w)**2," 108/3125=",mp.mpf(108)/3125," cap 27(1-w)w^1.5=",27*(1-w)*w**1.5)
# 7 widths/lifetime
ff=f; Q=60e3; m=9059.
G=(Q/ff)**2*Q*(1-(m/Q)**2)**2/(32*mp.pi); print("Gamma(Q->sigma d) h=1, 60 TeV:",G)
tau=6.582119569e-25/(1e-16*1.512e6/(16*mp.pi)); print("mirror mixing lifetime s:",tau)
# 8 strong scale, UV offset, mirror yield, hadron challenge
print("Lambda'/Lambda:",(1512/90.)**(2/27.)," offset:",mp.log(1512/90.)/(3*mp.pi))
print("mirror yield needed:",5.4*8.6e-11/.23803**3," light-mass factor 5.4^3:",5.4**3)
# 9 B-conserving cogenesis: ratio = m'_B/m_B if B_vis=-B_mir
print("cogenesis mirror baryon mass needed (GeV):",5.4*0.93827)
# rough SIDM estimate for mirror nucleons, m_pi'=25 MeV, m'_B=5.07 GeV, geometric 4pi/m_pi^2
mpi=25.; mB=5.07; sig_fm2=4*mp.pi*(hc/mpi)**2; sig_cm2=sig_fm2*1e-26
print("rough sigma/m cm^2/g:",sig_cm2/(mB*1.78266e-24))
