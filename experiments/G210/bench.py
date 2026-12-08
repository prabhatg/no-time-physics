"""Evolve an injected wave one occupied bond at a time using explicit electric links."""
import numpy as np
from device import *
def solve(id,graph,th,k,chi,var):
 arms=GRAPHS[graph];d=len(arms);L=len(arms[0]);allweights=sum(arms,[])+[TRUNK]
 def en(E):return sum(w*signed(e)**2 for w,e in zip(allweights,E))
 def gauss(E,at,j,h):
  div=[0]*(2+d*(L-1))
  for a in range(d):
   chain=[0,*range(2+a*(L-1),2+(a+1)*(L-1)),1]
   for h0 in range(L):
    e=E[a*L+h0];div[chain[h0]]+=e;div[chain[h0+1]]-=e
  div[1]+=E[-1];div[0]-=E[-1]
  loc=(2+j*(L-1)+h-1) if at=='inside' else (0 if at=='home' else 1)
  assert all((v-(i==loc)+(i==0))%5==0 for i,v in enumerate(div))
 def step(E,link,j,h,v,w):
  e=E[link];F=list(E);F[link]=(e-1)%5
  drive=allweights[link]*(signed(F[link])**2-signed(e)**2)
  U,sinks=hop(id,j,h,allweights[link],e,th,k,chi,var)
  for t,M in enumerate(sinks):
   a=M@v;out.loss[t]+=np.vdot(a,a).real
  return tuple(F),U@v,w+drive if var=='electric_meter' else 0
 out=Record(id);state=[]
 # Independent enumeration imposes the full source Gauss condition.
 import itertools
 for f in itertools.product(range(5),repeat=d):
  if sum(f)%5:continue
  E=tuple(e for e in f for _ in range(L))+(0,);gauss(E,'home',0,0)
  for j in range(d):
   state.append((j,E,initial(id)/np.sqrt(d*5**(d-1)),0,en(E) if var=='electric_meter' else -1))
 for h in range(L):
  nxt=[]
  for j,E,v,w,start in state:
   F,a,z=step(E,j*L+h,j,h,v,w)
   gauss(F,'far' if h+1==L else 'inside',j,h+1)
   nxt.append((j,F,a,z,start))
  state=nxt
 outputs={}
 for j,E,v,w,start in state:
  a=contact(id,j,d,th,var)@v
  for port in range(d):
   c=(int(port==j)+np.expm1(1j*th)/d)
   for mark,b in marks(id,var,j):
    token=port,E,w,start,mark
    outputs[token]=outputs.get(token,0.)+b*c*a
 for (port,E,w,start,mark),a in outputs.items():
  if port==0:
   E,a,w=step(E,-1,-1,0,a,w);gauss(E,'home',0,0)
  out.exit(int(port!=0),a,w,en(E),start,mark,[E[q*L] for q in range(d)]+[E[-1]])
 return out
