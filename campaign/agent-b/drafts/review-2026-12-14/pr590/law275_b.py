from mpmath import mp, erfc as _e, sqrt as _s
mpf=float
erfc=lambda x: float(_e(x)); sqrt=lambda x: float(_s(x))
mp.dps=30
ceil={'BBN before e+-':mpf('.02987')/1,'BBN after e+-':mpf('.02463'),'recombination':mpf('.00783')}
print("A's hits: beta in [0.1,0.3]; ratio to each ceiling:")
for k,b in ceil.items(): print(f"  {k}: beta ceiling {b}, hits need {mpf('0.1')/b:.1f} to {mpf('0.3')/b:.1f} x more")
# Omega_Lambda fluctuation scale today ~ c*beta with c ~ 2.08..2.73 (A's rms(F)/beta at two epochs)
for c in (mpf('2.082'),mpf('2.7253')):
    rms=c*mpf('.00783'); s=mpf('.65')/rms
    print(f"c={c}: rms Omega_L today at recombination ceiling {rms:.4f}; 0.65 is {s:.1f} sigma; one-sided Gaussian tail {erfc(s/sqrt(2))/2:.2e}")
# stationarity: rms(lambda)/rho_crit ~ beta * const at all epochs since 1/sqrt(V) ~ H^2
print("Because rms(lambda) ~ beta M^2/sqrt(V) and V ~ H^-4, the fractional size is ~beta at every epoch:")
print("a constant beta cannot be both <0.0078 at z=1090 and ~0.3 today.")
