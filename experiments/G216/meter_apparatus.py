"""Blinded-to-forecaster small calibration fixture. Produce only finite raw meter values."""
from common import *
from scipy.integrate import solve_ivp
def main():
 s=SHORT;d=json.loads(Path('short-records.json').read_text())['strong_contact']
 q=d['store_before_quanta']-d['store_after_quanta']
 assert q==d['bond_after_quanta']-d['bond_before_quanta']+d['heat_received_quanta']
 # Generator-only physical coupling in this synthetic apparatus.
 emitted=q*.00572
 end=solve_ivp(lambda e,m:[-math.sqrt(1-2*m[0]/s['a'])],(0,emitted),[s['m']],rtol=1e-12,atol=1e-14).y[0,-1]
 rng=np.random.default_rng(452103)
 raw=[]
 for i in range(N):
  bias=rng.normal(0,.005);row=dict(shot=i)
  for label,m in [('before',s['m']),('after',end)]:
   # Each balance measures locally supported proper force divided by a calibrated inertial test mass.
   lo,hi=s['lo'],s['hi']
   def hit(l,r):return r[0]-hi
   hit.terminal=True;hit.direction=1
   arm=solve_ivp(lambda l,r:[math.sqrt(1-2*m/r[0])],(0,1),[lo],events=hit,rtol=1e-11,atol=1e-13,max_step=.02).t_events[0][0]
   L=round(arm*1e6)/1e6;left=m/lo**2/math.sqrt(1-2*m/lo);right=m/hi**2/math.sqrt(1-2*m/hi)
   noise=rng.normal(0,SIG/math.sqrt(2))*L
   row[label+'_arm']=L;row[label+'_force_over_mass_lo']=left+bias+noise;row[label+'_force_over_mass_hi']=right+bias
  raw.append(row)
 write('meter-raw.csv',raw)
if __name__=='__main__':main()
