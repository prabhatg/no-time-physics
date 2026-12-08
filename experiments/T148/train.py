"""Local calibration with conditional breakup and address labels separately observed."""
import numpy as np
from tables import load,save
def run():
    hw=load('device.json');d=load('design.json');rng=np.random.default_rng(d['seed']);n=d['trials'];z=d['probe']
    c={'n':n,'aligned':int(sum(rng.integers(0,5,n)<4)),'inverse_pass':int(sum(rng.integers(0,5,n)<3))}
    c['free_mark']=[0.,1.]+[i+(i*hw['alpha'])+(i-1)*hw['beta']+max(i-2,0)*hw['gamma'] for i in (1,2,3)]
    c['four_mark']={w:4+4*hw['alpha']+3*hw['beta']+2*hw['gamma']+v for w,v in hw['delta'].items()}
    c['rod_gradient']=hw['spring'];c['isolated_force']=[k*z+h*z**3 for k,h in zip(hw['spring'],hw['hard'])]
    c['trimer_center_force']=hw['spring'][1]*z+(hw['hard'][1]+hw['trimer_hard'])*z**3
    c['omega_readings']=[hw['osc'][0]]+[hw['osc'][0]+x for x in hw['osc'][1:]]
    c['tomography_x']=[hw['spin_x'][0],sum(hw['spin_x'])]
    c['tomography_z']=[hw['spin_z'][0],hw['spin_z'][0]+hw['spin_z'][1],hw['spin_z'][0]+hw['spin_z'][2]]
    c['wave_delay']=[1.,2.];c['step_duration']=d['dt']
    save('calibration.json',c)
if __name__=='__main__':run()
