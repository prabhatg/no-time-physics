"""Freeze parameter-free spin multiplicities and absolute rate transfers."""
import json
from pathlib import Path
cfg=json.loads(Path('standards.json').read_text())
# H-like preparation is relaxed to the active subspace. Each electron in
# a He-like closed shell has a maximally mixed one-body spin reduction.
full_dim=(2*cfg['nuclear_spin_parent']+1)*(2*cfg['electron_spin']+1)
active_dim=2*cfg['active_hydrogen_F']+1
he_active_fraction=active_dim/full_dim
spin=(cfg['electrons_h']*cfg['hydrogen_active_fraction'])/(cfg['electrons_he']*he_active_fraction)
count=cfg['electrons_h']/cfg['electrons_he']
source=cfg['helium_ec_per_second']
sigma=cfg['helium_ec_se']
lo,hi=cfg['sensitivity_ec_contact_ratio']
out={'helium_per_electron_active_fraction':he_active_fraction,
     'relative_density_assumed':1.0,'ec':{},
     'beta_H_from_He':{},'beta_from_bare':dict(nominal=cfg['bare_beta_per_second'],se=cfg['bare_beta_se'])}
for law,ratio in [('spin_sector',spin),('electron_count',count)]:
    out['ec'][law]=dict(ratio=ratio,hydrogen_per_second=ratio*source,
                        calibration_only_se=ratio*sigma,ratio_envelope=[ratio*lo,ratio*hi])
for law,ratio in [('channel_specific',1.),('common_speedup',spin)]:
    out['beta_H_from_He'][law]=dict(ratio=ratio,rate=ratio*cfg['helium_beta_per_second'])
Path('forecasts.json').write_text(json.dumps(out,indent=2)+'\n')
