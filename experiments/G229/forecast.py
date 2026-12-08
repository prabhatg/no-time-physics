"""Route expansion through all laps. Coherent alternatives meet in the final records."""
from device import *
def solve(id,g,th,k,c,d,gamma,var):
 groups=GRAPHS[g];ws=weights(g);qs,cap=bank(id,var);out=Record(id,var,g)
 dims=list(map(len,groups));offset=np.cumsum([0,*dims[:-1]]);fields=source(g)
 norm=np.sqrt(len(qs)*len(fields))
 def route(lap,st,E,q,total,y):
  wires=groups[st];n=len(wires)
  for j,w in enumerate(wires):
   a=y/np.sqrt(n);idx=offset[st]+j;F=list(E);F[idx]=signed(E[idx]-1);F=tuple(F)
   fresh=q-w*(F[idx]**2-E[idx]**2)
   if not 0<=fresh<=cap:
    out.add('exit',('blocked',lap,st,j,E,q,total,0),a);continue
   U,sinks=hop(id,st,j,w,E[idx],q,th,k,c,d,gamma,var)
   for l,S in enumerate(sinks):out.add('exit',(('lost_plus','lost_minus')[l],lap,st,j,F,fresh,total,0),S@a)
   v=U@a
   for port in range(n):
    amp=(int(port==j)+np.expm1(1j*th)/n)*v if n>1 else v
    if port:
     out.add('exit',('side',lap,st,port,F,fresh,total,0),amp);continue
    if st+1<len(groups):
     route(lap,st+1,F,fresh,total,amp);continue
    click,stay=detector(id,var,fresh,th);miss=stay@amp
    out.add('visit',('incident',lap,F,fresh,total),amp)
    out.add('visit',('miss',lap,F,fresh,total),miss)
    if fresh>=2:out.add('exit',('home',lap,st,0,F,fresh-2,total,2),click@amp)
    if lap<LAPS[g]:route(lap+1,0,F,fresh,total,miss)
    else:out.add('exit',('timeout',lap,st,0,F,fresh,total,0),miss)
 for E in fields:
  for q in qs:route(1,0,E,q,energy(ws,E)+q,initial(id)/norm)
 return out
