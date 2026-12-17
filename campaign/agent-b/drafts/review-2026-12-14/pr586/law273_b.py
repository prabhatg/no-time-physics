from mpmath import mp, mpf, sqrt, pi
mp.dps=20
R=mpf('19817.32'); QG=mpf('1649677.9536'); cost=mpf('158601.19326')
print("budget R^(1/4) GeV", R**mpf('0.25'))
print("QG at which C2/R=1 (GeV^2), sqrt", QG/sqrt(cost), sqrt(QG/sqrt(cost)))
for q,g in [(1500,2200),(2000,2500),(1000,1000)]:
    print("Q,G",q,g,"cost/R", cost*(q*g/QG)**2)
mt=mpf('172.6'); print("top m^4/(16pi^2)/R", mt**4/(16*pi**2)/R)
print("bino relic .13315 vs Planck .1200+-.0012 sigma", (mpf('.13315')-mpf('.1200'))/mpf('.0012'))
print("force margin: limit/alpha", mpf('.36646443757')*3, " monotone bracket .300-.419 vs 1/3")
print("f^2/M (GeV) =", mpf('.938272'), " = proton mass in GeV")
