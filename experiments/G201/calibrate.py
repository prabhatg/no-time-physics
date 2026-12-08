"""Short material readings only. This program does not access a held configuration."""
import numpy as np
from io45 import load,save
def run():
    d=load('device.json'); plan=load('design.json')
    trials=plan['calibration_trials']
    rng=np.random.default_rng(plan['calibration_seed'])
    # For a singled-out broken pair, sample two equiprobable orientations;
    # one orientation admits the inverse reaction with a charged cell.
    passes=int(np.sum(rng.integers(0,2,trials)==0))
    a=d['hot_extension'];b=d['pair_extension']
    out={'oriented_open':passes,'attempts':trials,'unit_bond':1.,'hot_bond':1+a,
         'hot_pair':2+2*a+b,'hot_triple':{w:3+3*a+2*b+g for w,g in d['triple_extension'].items()},
         'unit_load_elongation':[1/d['cold_stiffness'],1/d['hot_stiffness']],
         'local_spin_gap':d['spin_gap'],'bead_mass':d['mass'],'cold_pulse_time':1.}
    save('calibration.json',out)
if __name__=='__main__':run()
