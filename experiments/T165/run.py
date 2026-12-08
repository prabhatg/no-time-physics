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
def fit():
 t,k,c,st,sk,sh=inherited_fit();rows=read('wrap-counts.csv')
 def meter(analyzer):
  sel=[r for r in rows if r['analyzer']==analyzer and r['selected']=='1' and r['initial_Q']=='4']
  a,b=[sum(int(r['count']) for r in sel if int(r['port'])==p) for p in (0,1)]
  x=(a-b)/(a+b);return x,(1-x*x)/(a+b)
 s,vs=meter('sin');x,vx=meter('cos');ang=np.arctan2(s,x);sw=np.sqrt((x*x*vs+s*s*vx)/(s*s+x*x)**2)
 delta=np.angle(np.exp(1j*(ang-4*k-c)))
 return t,k,c,delta,st,sk,sh,sw
def models(t,k,c,d):
 return [('no_wrap',t,k,c,0.,0.),('constant',t,k,c,d,0.),('bank_coupled',t,k,c,d,.63),('sine_mirror',t,k,c,np.pi-(4*k+c+d)-4*k-c,0.)]
def forecasts():
 id=Path('experiment.txt').read_text().strip();t,k,c,d,st,sk,sh,sw=fit();rows=[];sens=[]
 write('fit.csv',[dict(theta=t,kappa=k,chi=c,delta=d,theta_se=st,kappa_se=sk,chi_se=np.hypot(2.5*sk,sh),wrap_angle_se=sw,delta_se=np.sqrt(sw*sw+sh*sh+2.25*sk*sk),kappa_delta_cov=-1.5*sk**2,chi_delta_cov=3.75*sk**2-sh**2)])
 for graph in GRAPHS:
  for var in variants(id):
   for label,t0,k0,c0,d0,gamma in models(t,k,c,d):
    r=predict(id,graph,t0,k0,c0,d0,gamma,var).output()[0]
    for key,v in r.items():rows.append(dict(graph=graph,variant=var,model=label,reading=key,real=v.real,imag=v.imag))
    if graph=='return_fork' and var==variants(id)[0] and label in ('constant','bank_coupled'):
     acc=dict.fromkeys(r,0.)
     for dt,dk,dc,dd in [(st,0,0,0),(0,sk,-2.5*sk,-1.5*sk),(0,0,sh,-sh),(0,0,0,sw)]:
      hi=predict(id,graph,t+dt,k+dk,c+dc,d+dd,gamma,var).output()[0]
      lo=predict(id,graph,t-dt,k-dk,c-dc,d-dd,gamma,var).output()[0]
      for key in acc:acc[key]+=abs(hi[key]-lo[key])**2/4
     for key,v in acc.items():sens.append(dict(graph=graph,variant=var,model=label,reading=key,calibration_rms=np.sqrt(v)))
 write('predictions.csv',rows);write('sensitivity.csv',sens)
def held():
 from bench import solve
 id=Path('experiment.txt').read_text().strip();src=json.loads(Path('held.json').read_text());t,k,c,d=[src[n] for n in ('theta','kappa','chi','delta')]
 obs=[];fine=[];visits=[];checks=[];phase=[]
 for g in GRAPHS:
  for var in variants(id):
   for world,gamma in src['bank_worlds'].items():
    conf=dict(graph=g,variant=var,world=world)
    r,raw,enc=solve(id,g,t,k,c,d,gamma,var).output()
    alt=predict(id,g,t,k,c,d,gamma,var).output()[0];err=max(abs(v-alt[n]) for n,v in r.items());mass=sum(x[-1] for x in raw)
    assert abs(mass-1)<3e-12 and err<2e-10
    assert abs(r['home_encounters']-r['missed_home_encounters']-r['home'])<3e-12
    checks.append(dict(**conf,total_mass=mass,solver_error=err,home_miss_per_launch=1-r['home'],missed_visits=r['missed_home_encounters'],click_work_per_launch=r['home']))
    for key,v in r.items():obs.append(dict(**conf,reading=key,real=v.real,imag=v.imag))
    for x in raw:fine.append(dict(**conf,**dict(zip('terminal lap stage channel link_flux bank field_energy latch_energy initial_total mass'.split(),x))))
    for x in enc:visits.append(dict(**conf,**dict(zip('encounter lap link_flux pre_latch_bank initial_total mass'.split(),x))))
    if id[0]=='T':
     for port in ('home','side'):
      a,b,z=[r[port+'_'+v] for v in ('A','B','exchange')]
      gap=abs(z-a);disk=abs(b-a*a)-(1-abs(a)**2)
      phase.append(dict(**conf,port=port,exchange_gap=gap,disk_excess=disk,excluded=int(gap>.02 or disk>.0502)))
 write('observations.csv',obs);write('fine.csv.gz',fine);write('visits.csv.gz',visits);write('checks.csv',checks)
 spatial=[]
 for name,group in GRAPHS.items():
  # Reversible rod placements ignore the electrical source direction.
  edges=[(s,(s+1)%len(group)) for s,ports in enumerate(group) for _ in ports]
  def distance(edges):
   visited={0}
   for step in range(1,10):
    visited=visited|{b for a,b in edges if a in visited}
    if len(group)-1 in visited:return step
   raise ValueError('target disconnected')
  spatial.append(dict(graph=name,rod_placements=distance(edges+[(b,a) for a,b in edges]),directed_first_front=distance(edges),contacts_to_first_latch=len(group)))
 write('distance.csv',spatial)
 if phase:write('phase-tests.csv',phase)
 def z(r):return complex(float(r['real']),float(r['imag']))
 p={(r['graph'],r['variant'],r['model'],r['reading']):z(r) for r in read('predictions.csv')}
 a={(r['graph'],r['variant'],r['world'],r['reading']):z(r) for r in read('observations.csv')}
 scores=[];amb=[]
 for (g,v,w,n),val in a.items():
  desc=dict(graph=g,variant=v,reading=n)
  if w=='constant':amb.append(dict(**desc,error_floor=abs(val-a[g,v,'bank_coupled',n])/2))
  for label,*_ in models(t,k,c,d):
   er=abs(p[g,v,label,n]-val)
   scores.append(dict(**desc,world=w,model=label,error=er,passed=int(er<.01)))
 write('scores.csv',scores);write('ambiguity.csv',amb)
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 plt.rcParams.update({'svg.hashsalt':'B56-cyclic','font.family':'DejaVu Sans'})
 fig,ax=plt.subplots(figsize=(6.8,3.1),layout='constrained');x=np.arange(4)
 for i,(world,col) in enumerate([('constant','#16796e'),('bank_coupled','#a45c35')]):
  y=[max(r['error'] for r in scores if r['world']==world and r['model']==label) for label,*_ in models(t,k,c,d)]
  ax.bar(x+(.34*i-.17),y,.34,color=col,label=world.replace('_',' '))
 ax.axhline(.01,color='black',lw=.8,ls='--');ax.set_ylabel('Largest held error');ax.legend();ax.set_title(id+' · Cyclic flux and recurrent returns')
 ax.set_xticks(x,['no cyclic shift','constant','bank coupled','sine mirror']);fig.savefig('figure.svg',metadata={'Date':None});plt.close(fig)
if __name__=='__main__':{'predict':forecasts,'held':held}[sys.argv[1]]()
