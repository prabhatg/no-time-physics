"""LAW-0517. SI units. Nominal 171Yb+ frequencies from Olmschenk et al.,
Phys Rev A 76, 052314 (2007), Fig. 8 and text. Differential sign chosen +.
T is free evolution excluding the additional scan delay. No fit to figure data.
"""
from math import asin, log, pi, sin, sqrt
from sys import argv

h, c, e = 6.62607015e-34, 299792458, 1.602176634e-19
hbar = h / (2*pi)
rho = float(argv[1]) if len(argv)>1 else 1e-9
energy = (rho * (hbar*c)**3)**0.25
tau = hbar/energy
T, f, df = 0.8, 12642821000., 2430.

def rate(phase):
    return 2*sin(phase/2)**2/tau

x, dx = 2*pi*f*tau, 2*pi*df*tau
single = rate(x)
ind = single + rate(x+dx)
common = rate(dx)
assert 0 < x + dx < 1
calib = rate(asin(x))+rate(asin(x+dx))
assert calib >= ((2*pi*f)**2+(2*pi*(f+df))**2)*tau/2
for key, val in [('rho_J_m3', rho), ('energy_meV', energy/e*1000),
                 ('tau_s', tau), ('ell_m', c*tau), ('phase_rad', x),
                 ('single_Gamma_Hz', single), ('single_e_time_s', 1/single),
                 ('bare_minus_carrier_Hz', f-sin(x)/(2*pi*tau)),
                 ('independent_Gamma_Hz', ind), ('independent_e_time_s',1/ind),
                 ('independent_log10_Vratio_at_0.8s', -T*ind/log(10)),
                 ('common_Gamma_Hz', common), ('common_e_time_s',1/common),
                 ('frequency_calibrated_min_Gamma_pair_Hz', calib)]:
    print(f'{key} = {val:.12g}')
# Two sensitivity thresholds, neither a measured confidence bound.
for q in [0.1,0.5]:
    p = (-log(q)/T-common)/(ind-common)
    print(f'Vratio >= {q} requires private fraction <= {p:.10g} '
          '(bare phase, common plus private processes)')
