"""Physical layers: merge incident amplitudes before the next scattering or bank operation."""
from device import *
def solve(id,graph,th,k,c,wrap,var,plate):
 g=GRAPHS[graph];d0,d1=map(len,g);w=weights(graph);qs,cap=bank(id,var);rec=Record(id,graph,var)
 def check(E,location):
  # Home→M parallel links, M→F parallel links, F→H trunk.
  a=sum(E[:d0]);b=sum(E[d0:-1]);t=E[-1]
  div=(a-t,b-a,t-b)
  assert all((dv-int(j==location)+int(j==0))%5==0 for j,dv in enumerate(div))
 def merge(coll,key,value):
  coll[key]=coll.get(key,0.)+value
 items={}
 modes=[(i,j) for i in sectors(d0) for j in sectors(d1)]
 for a,b in modes:
  E=tuple(map(signed,a+b+(0,)));check(E,0)
  for q in qs:items[E,q,q+energy(w,E),0,0]=initial(id)/np.sqrt(len(modes)*len(qs))
 offset=0
 for st,n in enumerate((d0,d1,1)):
  hit={}
  for (E,q,total,mr,cp),y in items.items():
   for j in range(n):
    pos=offset+j;v=y/np.sqrt(n)
    F=list(E);F[pos]=signed(F[pos]-1);F=tuple(F)
    # Independent work metering uses the full Hamiltonian on the two field configurations.
    bank1=q+energy(w,E)-energy(w,F)
    if not 0<=bank1<=cap:
     rec.put(('blocked',pos,E,q,total,mr,cp),v);continue
    check(F,(st+1)%3)
    gate,sink=gates(id,st,j,w[pos],E[pos],th,k,c,wrap,var)
    for h,M in enumerate(sink):rec.put((('lost_plus','lost_minus')[h],pos,F,bank1,total,mr,cp),M@v)
    v=gate@v
    if st==2:rec.put(('home',0,F,bank1,total,mr,cp),v);continue
    # Program order: controlled write -> optional coherent copy -> controlled inverse.
    memory,backup=mr,cp
    if st==0 and id=='T156' and var!='blank':
     memory=(memory+j+1)%4
     if var=='copied_reversed':backup=(backup+memory)%4
     if var in ('reversed','copied_reversed'):memory=(memory-j-1)%4
    if st==1 and j==1:v=np.exp(1j*plate)*v
    for p in range(n):
     z=(int(p==j)+np.expm1(1j*th)/n)*v
     key=F,bank1,total,memory,backup
     if p:rec.put((('mid','far')[st],p,*key),z)
     else:merge(hit,key,z)
  offset+=n;items=hit
 return rec
