import mpmath as mp
mp.mp.dps=30
print("== 1. Swerve rule: shell (tau/2,tau], invariant volume t^3 dt sinh^2 r dr dOmega")
t=mp.symbols if False else None
Et=mp.quad(lambda t:t**4,[0.5,1])/mp.quad(lambda t:t**3,[0.5,1]); print(" E[t]/tau =",mp.nstr(Et,12)," 62/75 =",mp.nstr(mp.mpf(62)/75,12))
shell=4*mp.pi*mp.quad(lambda t:t**3,[0.5,1]); print(" count coefficient 4pi*int t^3 =",mp.nstr(shell,12)," = 3a/(tau/l)^4 with a=5pi/16:",mp.nstr(3*5*mp.pi/16,12))
for a in (mp.mpf(10)**6,mp.mpf(10)**12):
    surv=lambda y: mp.e**(-3*a*mp.quad(lambda u:u*u/mp.sqrt(1+u*u),[0,y]))
    EY2=mp.quad(lambda y:2*y*surv(y),[0,a**(-mp.mpf(1)/3),10*a**(-mp.mpf(1)/3),mp.inf])
    print(f" a={mp.nstr(a,3)}: E[Y^2] numeric {mp.nstr(EY2,10)}  Gamma(5/3) a^(-2/3) {mp.nstr(mp.gamma(mp.mpf(5)/3)*a**(-mp.mpf(2)/3),10)}")
print("== 2. Absolute rates, k = m^3 Gamma(5/3) a^(-2/3) / (6*62/75), tau=1/m")
lP=1/mp.mpf('1.22089e19')
def k(m,r): l=r*lP; a=5*mp.pi/16/(m*l)**4; return m**3*mp.gamma(mp.mpf(5)/3)*a**(-mp.mpf(2)/3)/(6*mp.mpf(62)/75)
for name,m in (("proton",.9383),("electron",.000511),("100 GeV dark particle",100)):
    print(f" {name}: k_A {mp.nstr(k(m,.29431),3)}  k_B {mp.nstr(k(m,.23301),3)} GeV^3")
print(" scaling exponent d ln k / d ln m:",mp.nstr(mp.diff(lambda x: mp.log(k(mp.e**x,.29431)),0),8)," (17/3 =",mp.nstr(mp.mpf(17)/3,8),")")
print("== 3. Free heating of an elementary dark particle over 10 Gyr: v^2 = 6 k t / m^2")
t10=mp.mpf('10e9')*mp.mpf('3.15576e7')*mp.mpf('1.519267e24')
for m in (100,):
    print(f" m={m} GeV: v_rms/c A {mp.nstr(mp.sqrt(6*k(m,.29431)*t10/m**2),4)}  B {mp.nstr(mp.sqrt(6*k(m,.23301)*t10/m**2),4)}")
for vmax,label in ((mp.mpf('1e-3'),'1e-3 c (halo scale)'),(mp.mpf('1.8e-3'),'1.8e-3 c (about 550 km/s, escape speed)')):
    for r,lab in ((.29431,'A'),(.23301,'B')):
        mlim=mp.findroot(lambda lm: mp.log(6*k(mp.e**lm,r)*t10/mp.e**(2*lm))-2*mp.log(vmax),mp.log(20))
        print(f" largest elementary mass with v_rms < {label}, length {lab}: {mp.nstr(mp.e**mlim,3)} GeV")
print("== 4. Whole-object rule for a 1 kg body (5.61e26 GeV), Compton horizon")
m=mp.mpf('5.6096e26'); print(" k =",mp.nstr(k(m,.29431),3),"GeV^3; v_rms after 1 s =",mp.nstr(mp.sqrt(6*k(m,.29431)*mp.mpf('1.519267e24')/m**2),3),"c (whole-object rule cannot hold; composition must be additive)")
