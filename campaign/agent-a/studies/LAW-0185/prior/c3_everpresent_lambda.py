# C3: Sorkin's everpresent Lambda. If spacetime volume is a count of elements N (unimodular-like),
# Lambda is conjugate to V and fluctuates as delta Lambda ~ 1/sqrt(V) in Planck units (l_P^2 Lambda ~ N^-1/2).
import math
tP=5.391247e-44          # s
H0=67.4*1e3/3.0857e22    # s^-1  (Planck 2018)
OmL=0.685
t0=13.79e9*3.15576e7     # s
obs=3*OmL*(H0*tP)**2     # Lambda * l_P^2 = 3 Omega_L H0^2 t_P^2
print(f"observed   Lambda l_P^2 = {obs:.3e}")
for name,T in [("H0^-1",1/H0),("t0",t0)]:
    N=(T/tP)**4
    print(f"V ~ ({name})^4 : N = {N:.3e} elements, predicted |Lambda| l_P^2 ~ N^-1/2 = {N**-0.5:.3e}  ratio obs/pred = {obs/N**-0.5:.2f}")
print("\nThe size matches to order one with no tuning, and the same rule predicts:")
print(" - Lambda tracks the matter density (rho_Lambda ~ H^2 at every epoch): no coincidence problem;")
print(" - Lambda fluctuates and can change sign: dark energy should look like an evolving w(z), not a constant;")
print(" - the size is set by counting, so the same density that sets G sets Lambda.")
print("Costs: the fluctuation amplitude alpha (order one) is a model input, and published fits find it")
print("hard to keep both supernova data and the CMB happy; this is a live test, not a solved problem.")
