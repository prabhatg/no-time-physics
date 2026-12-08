"""Coherent history enumeration with prefix work costs and terminal-field recombination."""
import numpy as np
from device import *
def solve(id,graph,th,k,c,wrap,var,plate):
 arms=GRAPHS[graph];sizes=list(map(len,arms));ws=weights(graph);qs,cap=bank(id,var)
 sectors0,sectors1=map(sectors,sizes);rec=Record(id,graph,var)
 coins=[coin(n,th) for n in sizes];psi=initial(id)
 norm=np.sqrt(len(sectors0)*len(sectors1)*len(qs))
 def route(st,E,q,total,marks,v):
  outgoing=range(sizes[st]) if st<2 else range(1)
  for j in outgoing:
   pos=(0,sizes[0],sum(sizes))[st]+j;w=ws[pos];a=E[pos];F=list(E);F[pos]=signed(a-1);F=tuple(F)
   new=q-w*(F[pos]**2-a*a);y=v/np.sqrt(len(outgoing))
   if not 0<=new<=cap:
    rec.put(('blocked',pos,E,q,total,*marks),y);continue
   op,sinks=gates(id,st,j,w,a,th,k,c,wrap,var)
   for l,m in enumerate(sinks):rec.put((('lost_plus','lost_minus')[l],pos,F,new,total,*marks),m@y)
   y=op@y
   if st==2:
    rec.put(('home',0,F,new,total,*marks),y);continue
   read=marker(id,var,j) if st==0 else marks
   if st==1 and j==1:y=y*np.exp(1j*plate)
   for p in range(sizes[st]):
    z=coins[st][p,j]*y
    if p==0:route(st+1,F,new,total,read,z)
    else:rec.put((('mid','far')[st],p,F,new,total,*read),z)
 for a in sectors0:
  for b in sectors1:
   E=tuple(map(signed,a+b))+(0,)
   for q in qs:route(0,E,q,energy(ws,E)+q,(0,0),psi/norm)
 return rec
