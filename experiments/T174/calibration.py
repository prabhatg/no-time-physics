"""Observed spring balance, displacement encoder, reference oscillator and local oscillators."""
import json,math,hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
def dump(p,x):Path(p).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def main():
 # These apparatus constants operate only in the controlled short acquisition.
 K=3.;omega_ref=1.31;omega=1.125*omega_ref;force=.48;zero=511
 def settled(F):
  z=solve_ivp(lambda t,y:(y[1],F-K*y[0]-2.5*y[1]),(0,40),[0.,0.],rtol=1e-11,atol=1e-14)
  return round(z.y[0,-1],10)
 x0=settled(0.);x1=settled(force);raw=[]
 counts=lambda x:round(zero+25000*x)
 period=2*math.pi/omega
 # Read an independent continuous reference oscillator at the ninth positive piston crossing.
 ref_cycles=round(9*period*omega_ref/(2*math.pi),10)
 wp=9/ref_cycles
 for x in (0,.20,-.20):
  for mat,bb in [('A',.51),('B',.78),('C',1.02)]:
   duration=.58/omega_ref
   # Meter counts reference turns + independent spring and doublet quadratures after a short hold.
   om1=omega_ref*(1.12+.64*x);om2=omega_ref*(2.53+bb*x*x)
   y=solve_ivp(lambda t,z:(-om1*z[1],om1*z[0],-om2*z[3],om2*z[2]),(0,duration),[1.,0.,1.,0.],rtol=1e-12,atol=1e-14).y[:,-1]
   raw.append(dict(material=mat,rod=x,reference_phase=.58,spring_re=y[0],spring_im=y[1],doublet_re=y[2],doublet_im=y[3]))
 dump('short-rotations.json',raw)
 a0=math.atan2(raw[0]['spring_im'],raw[0]['spring_re'])/.58
 b0=math.atan2(raw[0]['doublet_im'],raw[0]['doublet_re'])/.58
 a1=(math.atan2(raw[3]['spring_im'],raw[3]['spring_re'])/.58-a0)/.2
 bs={r['material']:(math.atan2(r['doublet_im'],r['doublet_re'])/.58-b0)/.04 for r in raw[3:6]}
 q=json.loads(Path('g231-short.json').read_text())['spring'];gravity=json.loads(Path('g227-source.json').read_text())['fit']
 result=dict(schema='piston-short-v1',spring=dict(force_standard=force,unloaded_rod=x0,loaded_rod=x1,stiffness_force_per_rod=force/(x1-x0)),pickup=dict(zero_count=counts(x0),loaded_count=counts(x1),counts_per_rod=(counts(x1)-counts(x0))/(x1-x0)),clock=dict(reference_radians_per_turn=2*math.pi,reference_subdivisions=4096,piston_frequency_per_reference_frequency=wp,piston_cycles=9,observed_reference_turns=ref_cycles),
  material=dict(rotor_free=a0,rotor_linear=a1,doublet_free=b0,doublet_quadratic=bs),
  source=dict(stored_fraction=q['bond_retained']/q['work_quanta'],heat_fraction=q['heat']/q['work_quanta'],work_quantum=q['work_quanta'],g227_kappa=gravity['kappa'],g227_trap_fraction=gravity['trap_fraction']),
  source_hashes={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ('g231-short.json','g227-source.json')})
 dump('piston-short.json',result)
if __name__=='__main__':main()
