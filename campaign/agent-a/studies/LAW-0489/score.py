"""LAW-0489 scoring under the rule frozen in gate.md. Reads data.csv. Standard library only."""
import csv
import math

rows = {r['id']: r for r in csv.DictReader(open('data.csv'))}


def val(i):
    return float(rows[i]['value']), float(rows[i]['sigma'])


MEC2 = 510.99895
print('LAW-0489 score. Rule frozen in gate.md: a held-out reading passes within two combined standard errors of the prediction.')
print('Every reading was already known to agree with special relativity. None is blind. None was used to fix the constant.')
print()
print('Calibration, already used in LAW-0488')
eps, seps = val('li-two-beam')
print(f'  two-beam excess {eps:.1e} +- {seps:.1e}: scale squared minus one. z = {eps / seps:+.2f}')
print()

readings = []
a_free, s_free = val('e-free')
a_trap, s_trap = val('e-trap')
gam_e = 1 + 100 / MEC2
lever_e = (gam_e - 1) / gam_e
d, sd = a_free - a_trap, math.hypot(s_free, s_trap)
readings.append(('gyro-electron', 'gyroscope, electron, no theory input', d / lever_e, sd / lever_e, 1.0, 'split'))
a_ring, s_ring = val('mu-ring')
a_sm, s_sm = val('mu-theory')
gam_mu = math.sqrt(1 + 1 / a_ring)
lever_mu = (gam_mu - 1) / gam_mu
d, sd = a_ring - a_sm, math.hypot(s_ring, s_sm)
readings.append(('gyro-muon', 'gyroscope, muon, conditional on theory', d / lever_mu, sd / lever_mu, 1.0, 'split'))
GAM_RING = 29.327
for key, label, fl, sfl, rest, srest in (
        ('life-mu-plus', 'weak clock, positive muon', 2.1966, 0.0020, 2.1969803, 0.0000022),
        ('life-mu-minus', 'weak clock, negative muon', 2.1948, 0.0010, 2.196998, 0.000031)):
    delta = fl / rest - 1
    sdel = math.hypot(sfl / rest, fl * srest / rest ** 2)
    readings.append((key, label, delta, sdel, 1 / GAM_RING - 1, 'gal'))
v, s = val('mass')
readings.append(('mass', 'mass coefficient', v, s, 1.0, 'gal'))
v, s = val('ruler')
readings.append(('ruler', 'ruler against clock carrier', v, s, None, None))
v, s = val('relay')
readings.append(('relay', 'relay, source independence', v, s, 1.0, 'gal'))

print('Held-out readings, prediction 0 in each case')
print(f'  {"reading":<42}{"value":>12}{"error":>11}{"z":>8}  verdict')
passed, zs = 0, []
for key, label, v, s, rival, which in readings:
    z = v / s
    zs.append(z)
    ok = abs(z) <= 2
    passed += ok
    print(f'  {label:<42}{v:>12.3e}{s:>11.2e}{z:>+8.2f}  {"pass" if ok else "FAIL"}')
n = len(readings)
print()
print(f'{passed} of {n} readings pass. The frozen rule requires all of them.')
print('TRANSFER VERDICT: ' + ('pass' if passed == n else 'FAIL under the frozen rule'))
worst = max(readings, key=lambda r: abs(r[2] / r[3]))
print(f'Largest departure: {worst[1]}, {worst[2] / worst[3]:+.2f} standard errors.')
p_one = math.erfc(2 / math.sqrt(2))
print(f'Chance that at least one of {n} independent true readings misses a two-standard-error gate: {1 - (1 - p_one) ** n:.3f}.')
print('The rule set no allowance for this. That is a flaw in the frozen design and is reported, not repaired.')
p_this = math.erfc(abs(worst[2] / worst[3]) / math.sqrt(2))
print(f'Two-sided chance of a departure this large in one reading: {p_this:.4f}; times {n} readings: {min(1.0, n * p_this):.3f}.')
print('No pooled significance is formed.')
print()
print('Rivals, natural log of Gaussian likelihood ratio in favour of the exchange rule')
for key, label, v, s, rival, which in readings:
    if which is None:
        continue
    name = 'commuting boosts' if which == 'split' else 'absolute counters'
    lr = ((v - rival) ** 2 - v ** 2) / (2 * s * s)
    print(f'  {label:<42} {name:<18} predicts {rival:+.5f}: ln LR = {lr:.3e}')
print('  a fixed spacetime gives the same prediction for every reading: ln LR = 0')
print('  a medium with a free rate function for each kind of clock makes no prediction for these readings')
print()
print('Sensitivity')
gam2 = 1 + 110 / MEC2
lever2 = (gam2 - 1) / gam2
d, sd = a_free - a_trap, math.hypot(s_free, s_trap)
print(f'  electron energy 110 keV in place of 100 keV: {d / lever2:.3e} +- {sd / lever2:.2e}, z unchanged at {d / sd:+.2f}')
delta = 2.1948 / 2.1969803 - 1
sdel = math.hypot(0.0010 / 2.1969803, 2.1948 * 0.0000022 / 2.1969803 ** 2)
print(f'  negative muon with the positive rest lifetime: {delta:.3e} +- {sdel:.2e}, z = {delta / sdel:+.2f}')
d_pm = 2.1966 - 2.1948
print(f'  positive against negative muon in flight: {d_pm / math.hypot(0.0020, 0.0010):+.2f} standard errors apart')
print(f'  relay limit from binary pulsars, below {float(rows["relay-limit"]["value"]):.0e}: consistent, not scored')
