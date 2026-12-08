from common import *
from geometry import Geometry,probes,travel
from scipy.integrate import solve_ivp
from ledger import register

def events(g,start,v):
 s=g.s;m=s['m'];b=s['b'];h=s['planes'][0];guide=.57;dwell=.055
 earlier=math.sqrt(1-guide**2)/guide*arm(m,h,b)+dwell
 W=(1+v)/math.sqrt((1-v**2)*f(m,b))
 def fn(r,z):
  u,W,t=z;_,mo,A=g.fields(u);dr=(1/W**2-f(mo,r))/2
  return [1/(A*dr),mo*W/r**2/dr,1/W/dr]
 sol=solve_ivp(fn,(b,s['planes'][1]),[start,W,earlier],t_eval=s['planes'],rtol=4e-10,atol=1e-12,method='DOP853',max_step=.07)
 if not sol.success:raise ValueError(sol.message)
 outputs=[]
 for r,(u,W,t) in zip(s['planes'],sol.y.T):
  _,mo,A=g.fields(u);z=W*W*f(mo,r);speed=(z-1)/(z+1)
  age=g.time(r,-1.6,u);outputs.append((u,t,speed,age,complex(math.cos(2*t),math.sin(2*t)),complex(math.cos(4.7*t),math.sin(4.7*t))))
 return outputs
RULES={'T162':['fitted','subcell_alias','central','all_through','zero'],'T163':['fitted','subcell_alias','equal_yield','mass_blind'],'T164':['fitted','subcell_alias','central','all_through','isotope_bias'],'G226':['fitted','subcell_alias','all_through','twice_rod'],'G227':['fitted','subcell_alias','central','all_through','zero']}
def main():
 typ=Path('experiment.txt').read_text().strip();cal=fitfile();rows=[]
 for name,s in CASES.items():
  cache={}
  for rule in RULES[typ]:
   k=0. if rule=='zero' else cal['kappa'];alpha=0. if rule=='all_through' else cal['trap_fraction']
   law='alias' if rule=='subcell_alias' else ('central' if rule=='central' else cal['schedule'])
   g=Geometry(s,k,alpha,law)
   if typ in ('T162','T163'):
    key=(k,alpha,law)
    if key not in cache:cache[key]=[events(g,u,v) for u in (-.95,-.25) for v in (.40,.59,.76)]
    result,_,_=register(cache[key],typ,rule)
   else:
    result=probes(g,typ)
    if rule=='twice_rod':
     for label in ('across','outside'):result[label+'/radar']=2*result[label+'/rod']
    if rule=='isotope_bias':
     for seq in ('ramsey','within_cell','echo'):
      p=result['B/'+seq+'/phase']*.78;result['B/'+seq+'/phase']=p;result['B/'+seq+'/coherence']=complex(math.cos(p),math.sin(p))
   for key,z in result.items():
    z=complex(z);rows.append(dict(layout=name,model=rule,obs=key,real=z.real,imag=z.imag))
 write('predictions.csv',rows)
if __name__=='__main__':main()
