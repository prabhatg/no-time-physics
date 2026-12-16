# Agent B: exterior first-harmonic identity behind the proposed dipole-rate test.
# For |z| < r: (1/pi) Int_0^{2pi} log|r e^{i phi} - z| e^{-i phi} d phi = -conj(z)/r.
from mpmath import mp, mpf, mpc, log, pi, quad, exp, fabs
mp.dps = 25
r = mpf(4)
for z in (mpc('0.3','0.1'), mpc('-1.2','0.7'), mpc('2.5','-1.9')):
    c1 = quad(lambda ph: log(abs(r*exp(1j*ph) - z))*exp(-1j*ph), [0, pi, 2*pi])/pi
    print("z", z, " first harmonic", c1, " -conj(z)/r", -z.conjugate()/r)
# Energy-weighted sum: the first harmonic of sum_i e_i log|r e^{i phi} - z_i| is -conj(sum_i e_i z_i)/r = -conj(Dipole)/r,
# and in the paraxial reciprocal model d(sum e_i x_i)/dt = total transverse momentum, which a known kick J sets.
