"""Independent simulated shutter/position survey, field grid, and frequency standards.

Only calibration cohorts are issued here. Each truncates at a different boundary
from the Ramsey analyzer, and no spin outcome is processed.
"""
from pathlib import Path
import json
import numpy as np

BASE = Path(__file__).resolve().parent
rng = np.random.default_rng(3489660941)
H = .120
T = 40.
N_PER_SHELL = 400_000
GAMMA = 183_200_000.
# Terminal position bins with edges on a separately surveyed ruler.
z_edges = np.linspace(0, 1., 161)
r_edges = np.linspace(0, .5, 81)
counts = {}
for shell, top in [('low', .25), ('mid', .5), ('high', .75), ('Hg', 1.)]:
    heights = rng.uniform(size=N_PER_SHELL) if shell == 'Hg' else top*rng.beta(1.,1.5,N_PER_SHELL)
    radii = .5*np.sqrt(rng.uniform(size=N_PER_SHELL))
    hist, _, _ = np.histogram2d(heights, radii, bins=(z_edges,r_edges))
    counts[shell] = hist.astype(int)
np.savez_compressed(BASE/'position-counts.npz', **counts)

# Shim vector's axial component in pT, relative to the holding-field reference.
# Cylinder locations come from the independent magnetometer survey.
rows = []
for case, linear, curve in [('linear+',.6,0),('linear-',-.6,0),('curve+',0,4),('curve-',0,-4)]:
    for z in [.04,.19,.37,.58,.76,.96]:
        for radius in [0.,.2,.43]:
            for _ in range(4):
                pT = (linear*z+curve*(z*z-.5*radius*radius))/(GAMMA*T*1e-12)
                rows.append([case,z,radius,pT+rng.normal(0,.06)])
standards = {
    'position_instrument': {'unit':'z/H and r/H', 'H_m':H, 'issued_per_shell':N_PER_SHELL,
                            'z_edges':z_edges.tolist(),'r_edges':r_edges.tolist(),
                            'fractional_ruler_sd':.0005,'common_z_zero_sd_in_H':.00015,
                            'common_r_zero_sd_in_H':.0001},
    'field_map':{'rows_case_z_r_pT':rows,'white_sd_pT':.06,'common_fractional_gain_sd':.0005},
    'clock_standards':{'neutron_gamma_abs_rad_s_T':GAMMA,'neutron_gamma_fractional_sd':.00015,
                       'mercury_over_neutron':.26,'ratio_sd':.00012,
                       'hold_s':T,'fractional_common_gate_sd':.0001},
    'blend':{'upper_count':int(rng.binomial(1_000_000,.5)),'issued':1_000_000},
}
(BASE/'standards.json').write_text(json.dumps(standards,indent=2)+'\n')
