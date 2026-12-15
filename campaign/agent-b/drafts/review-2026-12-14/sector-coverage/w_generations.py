"""Sector-coupled check on the LAW-0173 induced-gravity count.
W = sum over real scalars (1-6 xi) + N_Weyl - 4 N_gauge   (LAW-0173 convention)
M^2 l^2 = W / (24 pi); Einstein normalization M^2 l^2 = 1 needs W = 24 pi.
SM content per N_gen: 4 real Higgs scalars, 15 Weyl per generation, 12 gauge generators.
QCD asymptotic freedom: b0 = 11 - 2 n_f / 3 > 0 with n_f = 2 N_gen.
This is arithmetic on supplied conventions, not a derivation."""
from math import pi
target = 24 * pi
print(f"required W = 24*pi = {target:.4f}")
for xi in (0.0, 1/6):
    print(f"\nHiggs xi = {xi:.4f}")
    print(" Ngen   W     M^2l^2   QCD b0   AF?")
    for g in range(1, 10):
        W = 4 * (1 - 6 * xi) + 15 * g - 48
        b0 = 11 - 2 * (2 * g) / 3
        print(f" {g:3d} {W:6.1f}  {W/target:7.4f}  {b0:6.3f}   {'yes' if b0 > 0 else 'no'}")
    gmin = min(g for g in range(1, 20) if 4 * (1 - 6 * xi) + 15 * g - 48 > 0)
    gstar = (target - 4 * (1 - 6 * xi) + 48) / 15
    print(f" smallest Ngen with W>0: {gmin};  Ngen solving W=24pi: {gstar:.4f}")
# xi threshold that would let Ngen=2 give W>0
print(f"\nNgen=2 needs xi < {(1 - 18/4)/6:.4f} (negative, tachyonic during inflation per LAW-0174)")
