import numpy as np
from common import load,write,expid,length
from device import classical,quantum,receiver
def main():
 exp=expid();d=load('design.json');t=load('truth.json');obs=[];raw=[];rng=np.random.default_rng(d['clock_seed'])
 def add(c,w,k,x,res='exact',sigma=0.):obs.append(dict(case=c,world=w,resolution=res,observable=k,value=x,sigma_device=sigma))
 if exp=='G235':
  e=load('empirical.json')
  for name,s in [('local_meter','calibration'),('neutron_Rabi','neutron')]:raw.append(dict(instrument=name,g=e[s+'_g'],sigma=e[s+'_sigma'],unit=e['unit']))
  add('Grenoble','empirical','effective_g',e['neutron_g'],sigma=e['neutron_sigma'])
 else:
  for c in d['cases']:
   name=c['name']
   for world,ratio in (t['worlds'].items() if exp!='G233' else [('mechanical',1.)]):
    chi=t['reference_phase_per_unit_action']*ratio;cut=d['fock_cut'];hi=d['refine_cut']
    if exp=='T170':
     z,w,p,W,tail=quantum(c,chi,d['temperature_energy'],cut);zh,_,_,_,_=quantum(c,chi,d['temperature_energy'],hi)
     assert abs(z-zh)<1e-8
     dat=dict(fringe_x=z.real,fringe_y=z.imag,visibility=abs(z),phase=np.angle(z))
     for i,dist in enumerate(p):
      for j,v in enumerate(dist):raw.append(dict(case=name,world=world,mode=i,level=j,occupation=v,angular_frequency=w[i],fringe_x=z.real,fringe_y=z.imag,refinement=abs(z-zh)))
     for k,v in dat.items():add(name,world,k,v)
    elif exp=='T171':
     clean=[]
     for q,h in enumerate(d['clock_gains']):
      z,_,_,_,_=quantum(c,chi,d['temperature_energy'],cut,h)
      zh,_,_,_,_=quantum(c,chi,d['temperature_energy'],hi,h);assert abs(z-zh)<1e-8
      clean.append(d['rest_rates'][q]*length(c)+np.angle(z))
     # Independent cycles for each resolution and world. Within a cycle the servo is common.
     for sigma,res in zip(d['joint_sigma'],('fine','coarse')):
      R=d['joint_corr'];cov=sigma**2*np.array([[1.,R],[R,1.]])
      seen=np.array(clean)+rng.multivariate_normal([0.,0.],cov)
      for q,v in enumerate(seen):
       add(name,world,'angle'+str(q),v,res,sigma)
       raw.append(dict(case=name,world=world,resolution=res,probe=q,launch_phase=d['rest_rates'][q]*length(c),ideal_angle=clean[q],observed_angle=v,variance=sigma**2,covariance=sigma**2*R))
    elif exp=='G233':
     tracks=classical(c);v=tracks[-1]
     for j,r in enumerate(tracks):raw.append(dict(case=name,world=world,pulse=j,force=c['pulses'][j][1],dt=c['pulses'][j][0],**r))
     for k,x in dict(terminal_relative=v['relative'],terminal_support=v['support'],terminal_support_v=v['support_v'],action=v['signed_action'],work=v['work'],support_energy=v['support_kinetic']+v['mount_energy']).items():add(name,world,k,x)
    else:
     dat,rows=receiver(c,chi,d,cut);ref,_=receiver(c,chi,d,hi)
     assert max(abs(dat[k]-ref[k]) for k in dat)<1e-8
     raw.extend(dict(case=name,world=world,**z) for z in rows)
     for k,v in dat.items():add(name,world,k,v)
 write('observations.csv',obs);write('raw.csv',raw)
if __name__=='__main__':main()
