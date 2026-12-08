import numpy as np
from common import load,write,expid,length
from analytic import motion,coherence,calorimeter
def calc(exp,c,d,chi,mode):
 if exp=='T170':
  z,a,n,b2=coherence(c,chi,d['temperature_energy'],ideal=mode=='impulse')
  return dict(fringe_x=z.real,fringe_y=z.imag,visibility=abs(z),phase=a)
 if exp=='T171':
  return {'angle'+str(j):d['rest_rates'][j]*length(c)+coherence(c,chi,d['temperature_energy'],f)[1] for j,f in enumerate(d['clock_gains'])}
 if exp=='G233':
  w,q,p,A,W,r=motion(c,ideal=mode=='impulse',rigid=mode=='rigid');t=r[-1]
  return dict(terminal_relative=t['relative'],terminal_support=t['support'],terminal_support_v=t['support_v'],action=A,work=W,
              support_energy=.5*c['M']*t['support_v']**2+.5*c['K']*t['support']**2)
 return calorimeter(c,chi,d,ideal=mode=='saturated')
def run():
 exp=expid();d=load('design.json');fit=load('calibration.json');rows=[]
 def out(case,mode,tag,central,mn,pl):rows.append(dict(case=case,model=mode,observable=tag,forecast=central,minus_1sigma=mn,plus_1sigma=pl,sigma_cal=abs(pl-mn)/2))
 if exp=='G235':
  c=load('local_g.json')
  for name,e,h in [('universal',1,1),('passive_plus_2pct',1.02,1),('action_minus_4pct',1,.96),('degenerate',1.02,1.02**2)]:
   gain=e/np.sqrt(h);v=c['calibration_g']*gain;s=c['calibration_sigma']*gain
   out('Grenoble',name,'effective_g',v,v-s,v+s)
 else:
  for c in d['cases']:
   models={'T170':['shared','material_shift','impulse'],'T171':['shared','material_shift'],'G233':['finite','rigid','impulse'],'G234':['shared','material_shift','saturated']}[exp]
   for m in models:
    r=1.12 if m=='material_shift' else 1.
    data=[calc(exp,c,d,r*(fit['chi']+j*fit['sigma']),m) for j in (0,-1,1)]
    for key in data[0]:out(c['name'],m,key,*[z[key] for z in data])
 write('predictions.csv',rows)
if __name__=='__main__':run()
