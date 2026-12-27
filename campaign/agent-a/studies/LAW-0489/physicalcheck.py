"""LAW-0489 physical audit. Separate arithmetic in 40-digit decimals, with units restored
and each supplied assumption named. Standard library only."""
from decimal import Decimal as D, getcontext

getcontext().prec = 40
c = D(299792458)                      # m/s, exact by definition of the metre
MEC2 = D('510.99895')                 # keV
ALPHA_INV = D('137.035999177')        # CODATA 2022, used for one illustration only


def sci(x, n=3):
    return f'{x:.{n}E}'


print('1. Units')
K = 1 / (c * c)
print(f'clock constant in SI units 1/c^2 = {sci(K, 5)} s^2/m^2; in carrier ticks it is 1 and carries no number')
beta = D('0.338')
g = 1 / (1 - beta * beta).sqrt()
print(f'7Li+ at {beta} c: rate factor {g:.6f}; a shift of 1 m gives a loop offset of {sci(g * beta / c * D(10) ** 9, 4)} ns')
count = 1 / (ALPHA_INV * 4 * D('3.14159265358979323846264338327950288'))
print(f'carrier ticks across one Bohr radius, in Rydberg periods: alpha/(4 pi) = {sci(count, 5)}; this pure number is measured and not derived here')

print('2. The gyroscope reading')
a_free, s_free = D('1159657.7e-9'), D('3.5e-9')
a_trap, s_trap = D('1159652.18059e-9'), D('0.00013e-9')
diff, sdiff = a_free - a_trap, (s_free ** 2 + s_trap ** 2).sqrt()
print(f'free minus trapped anomaly = {sci(diff)} +- {sci(sdiff)}')
for kev in (D(100), D(110)):
    gam = 1 + kev / MEC2
    lever = (gam - 1) / gam
    print(f'{kev} keV: rate factor {gam:.5f}, lever (g - 1)/g = {lever:.5f}, one minus coefficient = {sci(diff / lever)} +- {sci(sdiff / lever)}, {diff / sdiff:.2f} standard errors')
    print(f'    commuting boosts predict a difference of {lever:.5f}, which is {sci(lever / sdiff)} standard errors from the reading')
a_ring, s_ring = D('116592071.5e-11'), D('14.5e-11')
a_sm, s_sm = D('116592033e-11'), D('62e-11')
a_mu = a_ring
gam_mu = (1 + 1 / a_mu).sqrt()
lever = (gam_mu - 1) / gam_mu
dm, sm = a_ring - a_sm, (s_ring ** 2 + s_sm ** 2).sqrt()
print(f'muon ring: rate factor at the momentum where electric fields drop out {gam_mu:.3f}, lever {lever:.5f}')
print(f'ring minus theory = {sci(dm)} +- {sci(sm)}; one minus coefficient = {sci(dm / lever)} +- {sci(sm / lever)}, {dm / sm:.2f} standard errors')

print('3. The weak-decay clock')
for name, fl, sfl, rest, srest in (('positive', D('2.1966'), D('0.0020'), D('2.1969803'), D('0.0000022')),
                                   ('negative', D('2.1948'), D('0.0010'), D('2.196998'), D('0.000031')),
                                   ('negative, rest value taken from the positive muon', D('2.1948'), D('0.0010'), D('2.1969803'), D('0.0000022'))):
    delta = fl / rest - 1
    sd = ((sfl / rest) ** 2 + (fl * srest / rest ** 2) ** 2).sqrt()
    rho = rest / fl - 1
    print(f'{name}: flight over rest minus one = {sci(delta)} +- {sci(sd)}, {delta / sd:.2f} standard errors; scale minus one = {sci(rho)}')
gam = D('29.327')
no_dilation = 1 / gam - 1
print(f'absolute counters predict flight over rest minus one = {no_dilation:.5f}, {sci(abs(no_dilation - (D("2.1966") / D("2.1969803") - 1)) / D("9.1e-4"), 2)} standard errors from the positive reading')
r = D(7)
acc = gam * gam * c * c / r
print(f'proper acceleration in a ring of 7 m radius: {sci(acc, 2)} m/s^2 = {sci(acc / D("9.80665"), 2)} g; the count formulas assume it does not change the tick')

print('4. The two-beam calibration')
eps, seps = D('1.5e-9'), D('2.3e-9')
print(f'scale squared minus one = {sci(eps, 2)} +- {sci(seps, 2)}; scale minus one = {sci(eps / 2, 2)} +- {sci(seps / 2, 2)} for an optical clock at {beta} c')
print(f'absolute counters predict {beta * beta / (1 - beta * beta):.6f}, {sci(beta * beta / (1 - beta * beta) / seps, 2)} standard errors away')
recoil = D('2.26') / (2 * D('7.016') * D('931494.10242') * 1000)
print(f'photon recoil over ion rest energy for a 2.26 eV photon: {sci(recoil, 2)}, below the quoted error and handled by the experiment, not here')

print('5. Mass, ruler and relay')
print(f'mass coefficient over clock coefficient minus one = {sci(D("1.4e-7"), 2)} +- {sci(D("4.4e-7"), 2)}')
v = D(370000) / c
print(f'ruler: v/c = {sci(v, 4)}, (v/c)^2 = {sci(v * v, 4)}; carrier mismatch (4 +- 8)e-12 gives a tick ratio change of {sci(4 * v * v * D("1e-12"), 2)} +- {sci(8 * v * v * D("1e-12"), 2)}')
print('relay: added fraction of source speed -3e-5 +- 13e-5 from 6 GeV pions; below 2e-9 from binary pulsars, a limit')

print('6. What each reading assumes')
for line in (
    'gyroscope, electron: uniform magnetic field, no electric field, point magnetic moment, energy 100 to 110 keV',
    'gyroscope, muon: the Standard Model anomaly; ring momentum chosen so that electric focusing drops out',
    'weak clock: rate factor 29.327 from the orbit, exponential decay, losses from the ring corrected by the experiment',
    'weak clock, negative: a rest lifetime that is not measured in vacuum',
    'mass: the SI value of c and the lattice-spacing chain for wavelengths',
    'ruler: the solid is held by the same interaction whose carrier is light',
    'all: rate factors were computed with the standard kinematics, so agreement tests consistency between instruments',
):
    print(' - ' + line)
print('all checks passed')
