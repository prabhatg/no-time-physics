import csv,gzip,io,json,sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from device import variants,GRAPHS,PLATES
from forecast import solve as predict
def write(name,rows):
 buf=io.StringIO()
 w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
 for r in rows:w.writerow({k:format(float(v),'.11g') if isinstance(v,(float,np.floating)) else v for k,v in r.items()})
 if name.endswith('.gz'):Path(name).write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
 else:Path(name).write_text(buf.getvalue())
def read(n):
 with open(n) as f:return list(csv.DictReader(f))
def fit():
 p,q,r=[int(row['accepted_port1'])/int(row['launches']) for row in read('calibration.csv')]
 si=1.5*(q-r);co=1-4.5*p;t=np.arctan2(si,co)
 tv=(co**2*2.25*(q*(1-q)+r*(1-r))+si**2*4.5**2*p*(1-p))/(350000*(co**2+si**2)**2)
 p,m,_=[int(r['launches']) for r in read('loop-counts.csv')]
 def quad(p,m):
  f=(p-m)/(p+m);return f,(1-f*f)/(p+m)
 rows={r['setting']:quad(int(r['plus']),int(r['minus'])) for r in read('quadratures.csv')}
 def phase(sine,cosine):
  s,vs=sine;c,vc=cosine;return np.arctan2(s,c),(c*c*vs+s*s*vc)/(c*c+s*s)**2
 k,kv=phase(quad(p,m),rows['low_cos']);phi,pv=phase(rows['high_sin'],rows['high_cos'])
 chi=np.angle(np.exp(1j*(phi-2.5*k)))
 return t,k,chi,np.sqrt(tv),np.sqrt(kv),np.sqrt(pv)
def cases(theta,k,c):
 return [('low_only',theta,k,0,0),('smooth',theta,k,c,0),('wrap',theta,k,c,.68),('sine_alias',theta,np.pi-k,c,0)]
def settings(id):
 for graph in GRAPHS:
  for plate,bias in PLATES.items():
   for var in variants(id):yield graph,plate,bias,var
def forecasts():
 id=Path('experiment.txt').read_text().strip();t,k,c,st,sk,sp=fit();rows=[];sense=[]
 write('fit.csv',[dict(theta=t,kappa=k,chi=c,theta_se=st,kappa_se=sk,high_phase_se=sp,chi_se=np.hypot(sp,2.5*sk),kappa_chi_covariance=-2.5*sk*sk)])
 for g,plate,bias,var in settings(id):
  for model,t0,k0,c0,z in cases(t,k,c):
   outputs=predict(id,g,t0,k0,c0,z,var,bias).summarize()[0]
   for name,v in outputs.items():rows.append(dict(graph=g,plate=plate,variant=var,model=model,reading=name,real=v.real,imag=v.imag))
   if g==next(iter(GRAPHS)) and plate=='plain' and var==variants(id)[0] and model in ('smooth','wrap'):
    acc={name:0 for name in outputs}
    for delta in ((st,0,0),(0,sk,-2.5*sk),(0,0,sp)):
     dt,dk,dc=delta
     hi=predict(id,g,t+dt,k+dk,c+dc,z,var,bias).summarize()[0]
     lo=predict(id,g,t-dt,k-dk,c-dc,z,var,bias).summarize()[0]
     for name in acc:acc[name]+=abs(hi[name]-lo[name])**2/4
    for name,v in acc.items():sense.append(dict(graph=g,plate=plate,variant=var,model=model,reading=name,complex_rms_one_sigma=np.sqrt(v)))
 write('predictions.csv',rows);write('sensitivity.csv',sense)
def held():
 from bench import solve
 id=Path('experiment.txt').read_text().strip();f=json.loads(Path('held.json').read_text());th,k,c=[f[n] for n in ('theta','kappa','chi')]
 obs=[];fine=[];audits=[];phase=[];memory=[]
 for g,plate,bias,var in settings(id):
  for world,wrap in f['wrap_worlds'].items():
   ident=dict(graph=g,plate=plate,variant=var,world=world)
   rec=solve(id,g,th,k,c,wrap,var,bias);out,raw=rec.summarize()
   direct=predict(id,g,th,k,c,wrap,var,bias).summarize()[0]
   diff=max(abs(v-direct[n]) for n,v in out.items());total=sum(x[-1] for x in raw)
   assert diff<2e-10 and abs(total-1)<3e-12
   for v in raw:
    fine.append(dict(**ident,**dict(zip(['terminal','channel','link_flux','bank','field_energy','initial_total','memory','copy','mass'],v))))
   audits.append(dict(**ident,closure=total,independent_delta=diff,home_miss=1-out['home_yield'],refused=out['blocked'],expired=0))
   for n,v in out.items():obs.append(dict(**ident,reading=n,real=v.real,imag=v.imag))
   if id[0]=='T':
    for port in ('home','nonhome_pad'):
     a,b,x=[out[port+'_'+s] for s in ('A','B','exchange')];gap=abs(x-a);disk=abs(b-a*a)-(1-abs(a)**2)
     phase.append(dict(**ident,port=port,exchange_gap=gap,disk_excess=disk,excluded=int(gap>.02 or disk>.0502)))
 write('observations.csv',obs);write('fine.csv.gz',fine);write('checks.csv',audits)
 if phase:write('phase-tests.csv',phase)
 def z(r):return complex(float(r['real']),float(r['imag']))
 pred={(r['graph'],r['plate'],r['variant'],r['model'],r['reading']):z(r) for r in read('predictions.csv')}
 vals={(r['graph'],r['plate'],r['variant'],r['world'],r['reading']):z(r) for r in read('observations.csv')}
 scores=[];floors=[]
 for (g,p,v,w,n),o in vals.items():
  core=dict(graph=g,plate=p,variant=v,reading=n)
  if w=='smooth':floors.append(dict(**core,worst_world_floor=abs(o-vals[g,p,v,'wrap',n])/2))
  for model,*_ in cases(0,0,0):
   err=abs(pred[g,p,v,model,n]-o);scores.append(dict(**core,world=w,model=model,error=err,passed=int(err<.01)))
  if id=='T156' and v in ('reversed','copied_reversed'):
   ref='blank' if v=='reversed' else 'held';e=abs(o-vals[g,p,ref,w,n])
   memory.append(dict(**core,world=w,reference=ref,reading_difference=e));assert e<1e-10
 write('scores.csv',scores);write('ambiguity.csv',floors)
 if memory:write('memory.csv',memory)
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 plt.rcParams.update({'svg.hashsalt':'B52-work-bank','font.family':'DejaVu Sans'})
 fig,ax=plt.subplots(figsize=(6.8,3.4),layout='constrained');xx=np.arange(4)
 for j,(world,color) in enumerate([('smooth','#147d72'),('wrap','#ad633b')]):
  y=[max(r['error'] for r in scores if r['model']==model and r['world']==world) for model,*_ in cases(0,0,0)]
  ax.bar(xx+(.32*j-.16),y,.32,label=world,color=color)
 ax.set_xticks(xx,['low only','full smooth','full wrap','sine alias']);ax.axhline(.01,color='black',lw=.8,ls='--')
 ax.set_ylabel('Largest absolute error');ax.set_title(id+' · Finite-bank serial interferometers');ax.legend()
 fig.savefig('figure.svg',metadata={'Date':None});plt.close(fig)
if __name__=='__main__':{'predict':forecasts,'held':held}[sys.argv[1]]()
