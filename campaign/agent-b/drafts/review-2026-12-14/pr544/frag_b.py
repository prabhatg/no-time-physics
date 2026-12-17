# Agent B independent checks for LAW-0253 (fragmentation timescale, coupling arithmetic, GW from fragmentation)
from mpmath import mp, mpf, log, sqrt, pi
mp.dps=30
M=mpf('2.435e18'); m=mpf('5e-12')            # reduced Planck mass, scalaron mass (GeV)
mI=mpf('10.78'); mu=mpf('0.11991'); P=mpf('7.86329028')
print("mI/m =", mI/m)
for seed in ['1e-5','4e-7','1e-9']:
    z=log(1/mpf(seed))/mu
    print(f"seed {seed}: {float(z):.1f} z = {float(z/P):.1f} inflaton periods = {float(z/mI*m):.3e} /m")
C=M**2*m**2; Bs=mpf(330814)
tr=C/Bs; T=mpf('159.5')
print("C =", C, " trace(159.5 GeV) =", tr, " trace/T^4 =", tr/T**4, " M/sqrt(B*) =", M/sqrt(Bs))
# sudden release energy and temperature at G=1500 GeV
G=mpf(1500); rho=G**4; g=mpf('106.75')
H=sqrt(rho/(3*M**2)); print("H_inf =", H, " u =", H/m)
Trh=(30*rho/(pi**2*g))**mpf('0.25'); print("T_rh(instant) =", Trh)
# GW from fragmentation: peak k ~ 0.4 mI today
k=mpf('0.4')*mI; T0=mpf('2.348e-13'); f_per_GeV=mpf('2.418e23')
f0=k*f_per_GeV*(T0/Trh)*(mpf("3.91")/g)**(mpf(1)/3)   # f = E/h for a mode of energy k
print("peak GW frequency today ~ %.3e Hz" % float(f0))
OmGW=mpf('4.2e-5')*mpf('0.05')*(H/k)**2*(mpf('3.91')/g)**(mpf(1)/3)
print("Omega_GW h^2 ~ %.2e  (H/k = %.2e)" % (float(OmGW), float(H/k)))
# low-scale check: relic ~ u^{5/2}, target u=5.692e-6 -> G
uL=mpf('5.692e-6'); GL=(3*M**2*(uL*m)**2)**mpf('0.25'); print("G at my target u:", GL, " A's fit 10.81043, ratio", GL/mpf('10.81043'))
print("relic ratio at 11 GeV from G^5 slope:", (mpf(11)/mpf('10.81043'))**5, " A: 1.09067")
# Drift challenge: Floquet multiplier vs A's frozen-cone factor, and Hubble drift per period
from mpmath import acosh, exp
tr_s=mpf('2.95687730122'); lam=exp(acosh(tr_s/2))
print("exact scalar multiplier per period:", lam, " A's cone bound per return: 2.4")
print("24-period growth exact: %.3e  bound 2.4^24 = %.3e" % (float(lam**24), float(mpf('2.4')**24)))
print("Hubble friction per inflaton period 3H P/mI = %.2e" % float(3*H*P/mI))
print("energy redshift over 24 periods: %.2e" % float(4*H*24*P/mI))
