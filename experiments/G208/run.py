import csv,json,sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from device import variants,GRAPHS
from forecast import solve as predict
def write(name,rows):
 with open(name,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
  for r in rows:w.writerow({k:format(float(v),'.11g') if isinstance(v,(float,np.floating)) else v for k,v in r.items()})
def read(name):
 with open(name) as f:return list(csv.DictReader(f))
def config():return Path('experiment.txt').read_text().strip()
def fit():
 x,plus,minus=[int(r['accepted_port1'])/int(r['launches']) for r in read('calibration.csv')]
 c=1-4.5*x;s=1.5*(plus-minus);t=np.arctan2(s,c)
 p,m,other=[int(r['launches']) for r in read('loop-counts.csv')]
 diff=(p-m)/(p+m);return t,np.arcsin(diff),1/np.sqrt(p+m)
def hypotheses(k):
 return [('junction_only',0,0),('quadratic',k,0),('higher_flux',k,.52),('other_branch',np.pi-k,0)]
def forecasts():
 th,k,se=fit();id=config();rows=[]
 write('fit.csv',[dict(theta=th,kappa=k,loop_standard_error=se,alias=np.pi-k)])
 for graph in GRAPHS:
  for var in variants(id):
   for name,k0,chi in hypotheses(k):
    for key,v in predict(id,graph,th,k0,chi,var).readings(var).items():
     rows.append(dict(graph=graph,variant=var,model=name,reading=key,real=v.real,imag=v.imag))
 write('predictions.csv',rows)
def distance(graph):
 # Count reversible rod placements along actual bonds, also propagate a directed signal front.
 arms=GRAPHS[graph];edges=[]
 for j,arm in enumerate(arms):
  path=['H',*[f'{j}.{h}' for h in range(len(arm)-1)],'F']
  edges+=list(zip(path,path[1:]))
 edges.append(('F','H'))
 def steps(pairs):
  seen={'H'}
  for t in range(1,20):
   seen=seen|{b for a,b in pairs if a in seen}
   if 'F' in seen:return t
  raise ValueError('no reachable far port')
 return steps(edges+[(b,a) for a,b in edges]),steps(edges)
def held():
 from bench import solve
 id=config();truth=json.loads(Path('held.json').read_text());obs=[];fine=[];checks=[];witness=[]
 for graph,arms in GRAPHS.items():
  for var in variants(id):
   for name,chi in truth['higher_flux'].items():
    th,k=truth['theta'],truth['kappa']
    a=solve(id,graph,th,k,chi,var);r=a.readings(var)
    b=predict(id,graph,th,k,chi,var).readings(var)
    delta=max(abs(v-b[key]) for key,v in r.items());total=r['home_yield']+r['far_yield']+sum(a.loss)
    assert delta<2e-11 and abs(total-1)<2e-12
    rod,front=distance(graph)
    checks.append(dict(graph=graph,variant=var,world=name,independent_solver_error=delta,
                       total=total,missed_home=1-r['home_yield'],timeout=0,rod_bonds=rod,first_far_exchange=front,
                       home_exchange_count=len(arms[0])+1))
    for key,v in r.items():
     obs.append(dict(graph=graph,variant=var,world=name,reading=key,real=v.real,imag=v.imag))
    for p,mark,field,init,w,e,m in a.fine:
     fine.append(dict(graph=graph,variant=var,world=name,port=['home','far'][p],mark=mark,field=field,
                      initial_energy=init if var=='electric_meter' else '',meter_work=w if var=='electric_meter' else '',
                      final_energy=e,absolute_mass=m))
    if id[0]=='T':
     for port in ('home','far'):
      A,B,C=[r[port+'_'+s] for s in ('A','B','exchange')]
      disk=abs(B-A*A)-(1-abs(A)**2);eq=abs(C-A)
      witness.append(dict(graph=graph,variant=var,world=name,port=port,disk_excess=disk,
                          exchange_gap=eq,robust_exclusion=int(eq>.02 or disk>.0502)))
 write('observations.csv',obs);write('fine.csv',fine);write('checks.csv',checks)
 if witness:write('phase-tests.csv',witness)
 def complexread(r):return complex(float(r['real']),float(r['imag']))
 P={(r['graph'],r['variant'],r['model'],r['reading']):complexread(r) for r in read('predictions.csv')}
 ob={(r['graph'],r['variant'],r['world'],r['reading']):complexread(r) for r in read('observations.csv')}
 scores=[];floors=[]
 for (g,v,n,key),value in ob.items():
  for model,*_ in hypotheses(0):
   err=abs(P[g,v,model,key]-value)
   scores.append(dict(graph=g,variant=v,world=n,model=model,reading=key,error=err,passed=int(err<.01)))
  if n=='quadratic':
   floor=abs(value-ob[g,v,'higher_flux',key])/2
   floors.append(dict(graph=g,variant=v,reading=key,irreducible_error=floor))
 write('scores.csv',scores);write('ambiguity.csv',floors)
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 plt.rcParams.update({'svg.hashsalt':'b48-local-loop','font.family':'DejaVu Sans'})
 fig,ax=plt.subplots(figsize=(6.7,3.4),layout='constrained');xx=np.arange(4)
 for offset,(world,col) in enumerate([('quadratic','#277d7c'),('higher_flux','#b36035')]):
  arr=[max(r['error'] for r in scores if r['world']==world and r['model']==model) for model,*_ in hypotheses(0)]
  ax.bar(xx+(.31*offset-.155),arr,.31,label=world.replace('_',' '),color=col)
 ax.axhline(.01,c='black',lw=.9,ls='--');ax.set_xticks(xx,['junction only','quadratic','higher flux','other branch'])
 ax.set_ylabel('Largest absolute error');ax.set_title(id+' · Two held graph topologies');ax.legend(fontsize=8)
 fig.savefig('figure.svg',metadata={'Date':None});plt.close(fig)
if __name__=='__main__':{'predict':forecasts,'held':held}[sys.argv[1]]()
