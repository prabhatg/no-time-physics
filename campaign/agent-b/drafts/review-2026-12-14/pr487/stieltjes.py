# Agent B: the five-mass shear response is a positive twice-subtracted (Kallen-Lehmann) form.
# Identity: (x+z)log(1+z/x) - z = z^2 * Int_x^inf (s-x)/s^2 * ds/(s+z), with density (s-x)/s^2 >= 0.
from mpmath import mp, mpf, log, quad, inf
mp.dps = 30
for x, z in ((mpf(1), mpf('0.7')), (mpf('0.5'), mpf(3)), (mpf(8), mpf('0.01'))):
    lhs = (x+z)*log(1+z/x) - z
    rhs = z**2*quad(lambda s: (s-x)/s**2/(s+z), [x, 10*x, inf])
    print("x", x, "z", z, "lhs", lhs, "rhs", rhs, "diff", lhs-rhs)
# With z = Q v(1-v), the spectral variable is s/(v(1-v)) >= 4x: pair threshold at 4 m^2.
# Paired kernel of one spectral atom in A = B + c1 Q + Q^2 rho/(s+Q): F(4Q)-4F(Q) = 12 s Q^2/((s+Q)(s+4Q)) > 0,
# and its ratio between Q=1/16 and Q=1/4 is (s+1)/(16s+1), the same r(s) as in the once-subtracted test.
Q = mpf(1)/4; s = mpf('13.291039')
F = lambda q: q**2/(s+q)
print("kernel check", F(4*Q)-4*F(Q), 12*s*Q**2/((s+Q)*(s+4*Q)))
Q2 = mpf(1)/16
print("ratio check", (F(4*Q2)-4*F(Q2))/(F(4*Q)-4*F(Q)), (s+1)/(16*s+1))
