"""Independent short calibration records and externally readable dwell instruments."""
import numpy as np
from base import load,save,write,times
def run():
 d=load('design.json');hw=load('hardware.json');src=load('B58-source.json')
 m=d['pilot_m'];period=d['grating_d'];k=2*np.pi/period;n=d['pilot_n'];rng=np.random.default_rng(d['pilot_seed']);rows=[]
 V=[];Y=[];Q=[];offers=[]
 for j in range(n):
  common=rng.normal(.03,.13);tof=1.41;start=rng.normal(.2,.01);records=[]
  work=[.11,.19,.26,.32][j%4];c=hw['third_fraction'];recovered=c*work+rng.normal(0,.002);heat=(1-c)*work+rng.normal(0,.002)
  for order in (-1,1):
   speed=common+order*k/(m*hw['chi'])+rng.normal(0,.004)
   finish=start+tof*speed;records.append((finish-start)/tof)
   rows.append(dict(pair=j,order=order,inertial_mass=m,period=period,launch_mark=start,arrival_mark=finish,flight=tof,offered_work=work,stored_dump=recovered,heat_dump=heat))
  V.append((records[1]-records[0])/2);Y.append(recovered);Q.append(heat);offers.append(work)
 V=np.array(V);u=np.array(offers);stored=np.array(Y);heat=np.array(Q)
 chi=k/(m*np.mean(V));sd=chi*np.hypot(.001,np.std(V,ddof=1)/np.sqrt(n)/np.mean(V))
 g=u@stored/(u@u);gs=np.hypot(.002/np.linalg.norm(u),.001*g)
 h=u@heat/(u@u);gref=src['chi']/chi
 save('calibration.json',dict(chi=chi,sigma_chi=sd,third_gap_fraction=g,sigma_fraction=gs,heat_fraction=h,
                              inferred_reference_conversion=gref,sigma_reference_conversion=gref*np.hypot(src['sigma']/src['chi'],sd/chi),
                              old_phase_gain=src['chi'],old_phase_sigma=src['sigma'],n=n))
 write('pilot.csv',rows)
 ticks=[]
 for c in d['cases']:
  x=0.
  for j,(w,t) in enumerate(zip(d['orders'],times(d,hw,c))):
   old=x;x=min(d['rail_length'],x+d['encoder_v']*t);pitch=d['encoder_pitch']
   # Quadratures of the interval's phase difference. Gear mark is cumulative and coarse.
   z=np.exp(1j*d['witness_omega']*t)
   ticks.append(dict(case=c,contact=j,offered_or_requested=w,osc_x=round(z.real,5),osc_y=round(z.imag,5),
                     start_tick=round(old/pitch),end_tick=round(x/pitch),end_stop=int(x>=d['rail_length'])))
 write('local-records.csv',ticks)
if __name__=='__main__':run()
