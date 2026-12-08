"""Direct history amplitudes with bond-local work, conditioned release and one retry."""
from device import *
def solve(id,g,params,var):
 t,*_=params;n=GRAPHS[g];edges=geometry(g);qs,cap=bank(id,var);out=Record(id,var,g)
 C=lambda d,i,j:int(i==j)+np.expm1(1j*t)/d
 def jump(idx,stage,a,b,E,q,total,v):
  end=list(E);end[idx]=signed(end[idx]-1);end=tuple(end);w=edges[idx][2];new=q-w*(end[idx]**2-E[idx]**2)
  if not 0<=new<=cap:
   out.add('end',('blocked',idx,stage,E,q,total),v);return None
  U,sinks=gate(id,stage,a,b,w,E[idx],q,*params,var)
  for l,M in enumerate(sinks):out.add('end',(('lost_plus','lost_minus')[l],idx,stage,end,new,total),M@v)
  return end,new,U@v
 def receive(step,E,q,T,v):
  outcome=(step,E,q,T);out.add('event',('incident',*outcome),v)
  p=np.sin(t/2)**2 if q>=2 else 0.;m=np.sqrt(1-p)*v
  out.add('event',('miss',*outcome),m)
  if q>=2:
   for label,P in zip(('work','heat','retained'),reset(id,var)):
    cells=4 if label=='heat' else 1
    for cell in range(cells):out.add('end',(label,cell,step,E,q-2,T),np.sqrt(p/cells)*P@v)
  if step==2:out.add('end',('timeout',0,step,E,q,T),m);return
  for h in (0,1):
   z=jump(len(edges)-2+h,3+h,-1,-1,E,q,T,m)
   if z is None:return
   E,q,m=z
  receive(2,E,q,T,m)
 fields=source(g);amp=initial(id)/np.sqrt(len(fields)*len(qs)*2)
 for E0 in fields:
  for q0 in qs:
   T=q0+energy(g,E0)
   for a in (0,1):
    one=jump(a,0,a,-1,E0,q0,T,amp)
    if one is None:continue
    E,q,v=one
    for b in range(n):
     # Fourier fan at A_a has a distinct phase signature on the two incoming rails.
     two=jump(2+a*n+b,1,a,b,E,q,T,np.exp(2j*np.pi*a*b/n)*v/np.sqrt(n))
     if two is None:continue
     F,Q,w=two
     out.add('end',('side',b,1,F,Q,T),C(2,1,a)*w)
     three=jump(2+2*n+b,2,-1,b,F,Q,T,C(2,0,a)*w)
     if three is None:continue
     R,U,x=three
     for port in range(1,n):out.add('end',('side',port,2,R,U,T),C(n,port,b)*x)
     receive(1,R,U,T,C(n,0,b)*x)
 return out
