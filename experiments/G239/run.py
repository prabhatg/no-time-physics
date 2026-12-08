import csv,gzip,io,json,sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from device import variants,GRAPHS
from forecast import solve as predict
def write(name,rows):
 buf=io.StringIO()
 w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
 for r in rows:w.writerow({k:format(float(v),'.11g') if isinstance(v,(float,np.floating)) else v for k,v in r.items()})
 if name.endswith('.gz'):Path(name).write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
 else:Path(name).write_text(buf.getvalue())
def read(n):
 with open(n) as f:return list(csv.DictReader(f))
def inherited_fit():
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
def angle(rows):
 def calc(an):
  sel=[r for r in rows if r['analyzer']==an and int(r['left_E'])==2 and int(r['right_E'])==2]
  p,m=[sum(int(r['count']) for r in sel if int(r['port'])==ch) for ch in (0,1)];v=(p-m)/(p+m)
  return v,(1-v*v)/(p+m)
 s,vs=calc('sin');c,vc=calc('cos');return np.arctan2(s,c),(c*c*vs+s*s*vc)/(s*s+c*c)**2
def principal(x):return np.angle(np.exp(1j*x))
def fit():
 t,k,c,st,sk,sh=inherited_fit();w2,v2=angle([r for r in read('wrap-counts.csv') if r['initial_Q']=='4'])
 scan=read('bank-scan.csv');(w5,v5),(w6,v6),(w9,v9)=[angle([r for r in scan if int(r['prewrap_Q'])==q]) for q in (5,6,9)]
 v0=1/(1/v2+1/v5);base=w2+v0*principal(w5-w2)/v5
 delta=principal(base-4*k-c);gamma=principal(w6-base);slope=principal(w9-w6)/3
 return (t,k,c,delta,gamma,slope),(st,sk,sh,np.sqrt(v0),np.sqrt(v6),np.sqrt(v9))
def candidates(x):
 t,k,c,d,h,s=x
 return [('low_only',(t,k,c,d,0,0,0)),('step_only',(t,k,c,d,h,0,0)),('ramp',(*x,0)),('resonant',(*x,.57))]
def ep(q,par):
 t,k,c,d,h,s,z=par;return 4*k+c+d+h*(q>=6)+s*max(0,q-6)+z*(q==8)
def local_probs(q,w):
 out={}
 for an,z in [('cos',1),('sin',1j)]:
  for ch in (0,1):
   out[an,2,2,ch,q-2]=abs(1+(-1)**ch*z*np.exp(-1j*w))**2/8
   out[an,-2,1,ch,q+4]=.125;out[an,1,-2,ch,q+1]=.125
 return out
def forecasts():
 id=Path('experiment.txt').read_text().strip();x,sd=fit();t,k,c,d,h,s=x;st,sk,sh,sb,s6,s9=sd;rows=[];senses=[];local=[]
 write('fit.csv',[dict(theta=t,kappa=k,chi=c,delta=d,high_step=h,high_slope=s,delta_se=np.sqrt(sb*sb+sh*sh+2.25*sk*sk),step_se=np.hypot(sb,s6),slope_se=np.hypot(s6,s9)/3,step_slope_cov=-s6*s6/3)])
 for model,params in candidates(x):
  for (an,l,r,p,q),v in local_probs(8,ep(8,params)).items():local.append(dict(model=model,analyzer=an,left_E=l,right_E=r,port=p,final_Q=q,predicted_mass=v))
  for g in GRAPHS:
   for var in variants(id):
    obs=predict(id,g,params,var).output()[0]
    for key,v in obs.items():rows.append(dict(graph=g,variant=var,model=model,reading=key,real=v.real,imag=v.imag))
    if model in ('ramp','resonant') and g=='four_paths' and var==variants(id)[0]:
     acc=dict.fromkeys(obs,0.)
     for diff in [(st,0,0,0,0,0),(0,sk,-2.5*sk,-1.5*sk,0,0),(0,0,sh,-sh,0,0),(0,0,0,sb,-sb,0),(0,0,0,0,s6,-s6/3),(0,0,0,0,0,s9/3)]:
      a=np.array(x);j=np.array(diff);hi=predict(id,g,(*tuple(a+j),params[-1]),var).output()[0];lo=predict(id,g,(*tuple(a-j),params[-1]),var).output()[0]
      for key in acc:acc[key]+=abs(hi[key]-lo[key])**2/4
     for key,v in acc.items():senses.append(dict(graph=g,variant=var,model=model,reading=key,calibration_rms=np.sqrt(v)))
 write('predictions.csv',rows);write('sensitivity.csv',senses);write('short-predictions.csv',local)
def held():
 from bench import solve
 from short import physical,sample
 id=Path('experiment.txt').read_text().strip();cfg=json.loads(Path('held.json').read_text());x=[cfg[n] for n in ('theta','kappa','chi','delta','gamma','slope')]
 obs=[];fine=[];vis=[];checks=[];phase=[];short=[];draws=[];rng=np.random.default_rng(cfg['seed'])
 P={(r['model'],r['analyzer'],int(r['left_E']),int(r['right_E']),int(r['port']),int(r['final_Q'])):float(r['predicted_mass']) for r in read('short-predictions.csv')}
 for world,zeta in cfg['worlds'].items():
  prob=physical(cfg,8,zeta)
  for key,m in sample(prob,rng,cfg['launches']):
   an,l,r,p,q=key;z=m/cfg['launches'];desc=dict(world=world,analyzer=an,left_E=l,right_E=r,port=p,final_Q=q)
   draws.append(dict(**desc,count=m,launches=cfg['launches'],exact_mass=prob[key]))
   for model,_ in candidates(x):
    err=abs(z-P[model,*key]);short.append(dict(**desc,model=model,error=err,passed=int(err<.01)))
  for g in GRAPHS:
   for var in variants(id):
    ident=dict(graph=g,variant=var,world=world)
    r,raw,events=solve(id,g,(*x,zeta),var).output();alt=predict(id,g,(*x,zeta),var).output()[0]
    diff=max(abs(v-alt[k]) for k,v in r.items());mass=sum(z[-1] for z in raw)
    assert diff<2e-10 and abs(mass-1)<3e-12 and abs(r['incident_visits']-r['missed_visits']-r['home'])<3e-12
    checks.append(dict(**ident,total=mass,independent_delta=diff,home_miss=1-r['home'],paid_work=r['home'],memory_work=r['work'],wall_heat=r['heat']))
    for key,v in r.items():obs.append(dict(**ident,reading=key,real=v.real,imag=v.imag))
    for row in raw:fine.append(dict(**ident,**dict(zip('terminal channel encounter_or_stage links bank field work_export heat_export retained_latch initial_total mass'.split(),row))))
    for row in events:vis.append(dict(**ident,**dict(zip('event encounter links bank initial_total mass'.split(),row))))
    if id[0]=='T':
     for port in ('home','side'):
      a,b,ex=[r[port+'_'+n] for n in ('A','B','exchange')];gap=abs(ex-a);disk=abs(b-a*a)-(1-abs(a)**2)
      phase.append(dict(**ident,port=port,exchange_gap=gap,disk_excess=disk,excluded=int(gap>.02 or disk>.0502)))
 write('short-held.csv',draws);write('short-scores.csv',short);write('checks.csv',checks);write('observations.csv',obs);write('fine.csv.gz',fine);write('visits.csv.gz',vis)
 if phase:write('phase-tests.csv',phase)
 def complexval(r):return complex(float(r['real']),float(r['imag']))
 p={(r['graph'],r['variant'],r['model'],r['reading']):complexval(r) for r in read('predictions.csv')};a={(r['graph'],r['variant'],r['world'],r['reading']):complexval(r) for r in read('observations.csv')};scores=[];floors=[]
 for (g,v,w,k),o in a.items():
  ident=dict(graph=g,variant=v,reading=k)
  if w=='ramp':floors.append(dict(**ident,error_floor=abs(o-a[g,v,'resonant',k])/2))
  for model,_ in candidates(x):
   err=abs(p[g,v,model,k]-o);scores.append(dict(**ident,model=model,world=w,error=err,passed=int(err<.01)))
 write('scores.csv',scores);write('ambiguity.csv',floors)
 from device import geometry
 ds=[]
 for g,n in GRAPHS.items():
  ar=[(k,l) for k,l,w in geometry(g)];target=3+n-1
  def bfs(edges):
   seen={0}
   for h in range(1,10):
    seen|={l for k,l in edges if k in seen}
    if target in seen:return h
   raise ValueError()
  ds.append(dict(graph=g,rod_bonds=bfs(ar+[(l,k) for k,l in ar]),directed_signal_bonds=bfs(ar),first_latch_bonds=3,retry_bonds=2))
 write('distance.csv',ds)
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 plt.rcParams.update({'svg.hashsalt':'B60-bank-braid','font.family':'DejaVu Sans'})
 fig,ax=plt.subplots(figsize=(6.8,3.1),layout='constrained');xx=np.arange(4)
 for j,(w,col) in enumerate([('ramp','#16817c'),('resonant','#ab603b')]):
  ys=[max(s['error'] for s in scores if s['world']==w and s['model']==name) for name,_ in candidates(x)]
  ax.bar(xx+.34*j-.17,ys,.34,color=col,label=w)
 ax.set_xticks(xx,['constant','step only','ramp','local resonance']);ax.axhline(.01,c='black',lw=.8,ls='--');ax.set_ylabel('Maximum held observable error');ax.set_title(id+' · Shared bank calibration');ax.legend()
 fig.savefig('figure.svg',metadata={'Date':None});plt.close(fig)
if __name__=='__main__':{'predict':forecasts,'held':held}[sys.argv[1]]()
