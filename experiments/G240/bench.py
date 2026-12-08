"""Propagate vertex envelopes and recombine before the next operation."""
from device import *
def solve(id,g,params,var):
 t,*_=params;n=GRAPHS[g];edges=geometry(g);qs,cap=bank(id,var);out=Record(id,var,g)
 def check(E,loc):
  div=[0]*(n+4)
  for e,(x,y,w) in zip(E,edges):div[x]+=e;div[y]-=e
  assert all((v-(x==loc)+(x==0))%5==0 for x,v in enumerate(div))
 def plus(db,key,v):db[key]=db.get(key,0.)+v
 def move(data,stage):
  result={}
  for (idx,a,b,E,q,T),v in data.items():
   x,y,w=edges[idx];check(E,x)
   F=list(E);F[idx]=signed(E[idx]-1);F=tuple(F);fresh=q+energy(g,E)-energy(g,F)
   if not 0<=fresh<=cap:out.add('end',('blocked',idx,stage,E,q,T),v);continue
   check(F,y);U,sinks=gate(id,stage,a,b,w,E[idx],q,*params,var)
   for l,M in enumerate(sinks):out.add('end',(('lost_plus','lost_minus')[l],idx,stage,F,fresh,T),M@v)
   plus(result,(a,b,F,fresh,T),U@v)
  return result
 data={};fields=source(g)
 for E in fields:
  for q in qs:
   for a in (0,1):data[a,a,-1,E,q,q+energy(g,E)]=initial(id)/np.sqrt(2*len(qs)*len(fields))
 data=move(data,0);middle={}
 for (a,_,E,q,T),v in data.items():
  for b in range(n):plus(middle,(2+a*n+b,a,b,E,q,T),np.exp(2j*np.pi*a*b/n)*v/np.sqrt(n))
 branches=move(middle,1);near={}
 for (a,b,E,q,T),v in branches.items():near.setdefault((b,E,q,T),{})[a]=v
 third={}
 for (b,E,q,T),m in near.items():
  shared=np.expm1(1j*t)*sum(m.values())/2
  out.add('end',('side',b,1,E,q,T),shared+m.get(1,0.))
  plus(third,(2+2*n+b,-1,b,E,q,T),shared+m.get(0,0.))
 back=move(third,2);home={}
 for (_,b,E,q,T),v in back.items():home.setdefault((E,q,T),{})[b]=v
 arrival={}
 for (E,q,T),m in home.items():
  shared=np.expm1(1j*t)*sum(m.values())/n
  for ch in range(1,n):out.add('end',('side',ch,2,E,q,T),shared+m.get(ch,0.))
  plus(arrival,(E,q,T),shared+m.get(0,0.))
 for receipt in (1,2):
  retry={}
  for (E,q,T),v in arrival.items():
   out.add('event',('incident',receipt,E,q,T),v)
   amp=np.sin(t/2) if q>=2 else 0.;surv=np.sqrt(1-amp**2)*v
   out.add('event',('miss',receipt,E,q,T),surv)
   if q>=2:
    W,H,L=reset(id,var);ex=amp*v
    out.add('end',('work',0,receipt,E,q-2,T),W@ex);out.add('end',('retained',0,receipt,E,q-2,T),L@ex)
    for cell in range(4):out.add('end',('heat',cell,receipt,E,q-2,T),.5*H@ex)
   if receipt==2:out.add('end',('timeout',0,receipt,E,q,T),surv)
   else:plus(retry,(len(edges)-2,-1,-1,E,q,T),surv)
  if receipt==1:
   retry=move(retry,3);end=move({(len(edges)-1,-1,-1,E,q,T):v for (_,__,E,q,T),v in retry.items()},4)
   arrival={(E,q,T):v for (_,__,E,q,T),v in end.items()}
 return out
