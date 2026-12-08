"""Independent stage recursion over coherent incoming amplitudes with full-field energy checks."""
from device import *
def solve(id,g,th,k,c,d,gamma,var):
 groups=GRAPHS[g];ws=weights(g);qs,cap=bank(id,var);out=Record(id,var,g);lengths=list(map(len,groups));N=len(groups)
 offsets=[sum(lengths[:u]) for u in range(N)]
 def check(E,loc):
  stream=[sum(E[o:o+n]) for o,n in zip(offsets,lengths)]
  assert all((stream[v]-stream[v-1]-(v==loc)+(v==0))%5==0 for v in range(N))
 def merge(db,key,v):db[key]=db.get(key,0.)+v
 modes=source(g);start={};amplitude=initial(id)/np.sqrt(len(modes)*len(qs))
 for E in modes:
  check(E,0)
  for q in qs:start[E,q,q+energy(ws,E)]=amplitude
 for lap in range(1,LAPS[g]+1):
  for st,n in enumerate(lengths):
   local={}
   for (E,q,total),inc in start.items():
    for j in range(n):
     idx=offsets[st]+j;w=ws[idx];a=inc/np.sqrt(n);F=list(E);F[idx]=signed(E[idx]-1);F=tuple(F)
     new=q+energy(ws,E)-energy(ws,F)
     if not 0<=new<=cap:
      out.add('exit',('blocked',lap,st,j,E,q,total,0),a);continue
     check(F,(st+1)%N);U,sinks=hop(id,st,j,w,E[idx],q,th,k,c,d,gamma,var)
     for l,S in enumerate(sinks):out.add('exit',(('lost_plus','lost_minus')[l],lap,st,j,F,new,total,0),S@a)
     mode=local.setdefault((F,new,total),{})
     merge(mode,j,U@a)
   start={}
   for (F,q,total),mode in local.items():
    joint=np.expm1(1j*th)*sum(mode.values())/n if n>1 else 0
    for p in range(n):
     v=mode.get(p,0.)+joint
     if p:out.add('exit',('side',lap,st,p,F,q,total,0),v)
     else:merge(start,(F,q,total),v)
  again={}
  for (F,q,total),v in start.items():
   click,stay=detector(id,var,q,th);w=stay@v
   out.add('visit',('incident',lap,F,q,total),v);out.add('visit',('miss',lap,F,q,total),w)
   if q>=2:out.add('exit',('home',lap,N-1,0,F,q-2,total,2),click@v)
   if lap==LAPS[g]:out.add('exit',('timeout',lap,N-1,0,F,q,total,0),w)
   else:again[F,q,total]=w
  start=again
 return out
