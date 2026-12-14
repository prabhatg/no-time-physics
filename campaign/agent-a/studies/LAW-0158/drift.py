"""First jet of the physical quartic on X, extending LAW-0157 quartic.py."""
from bench import *
from geometry import v,w
from screen import fields
from itertools import combinations
import csv
import quartic as m

def score(q,mode,writer):
 m.q=q
 dv=[0]*14
 if mode=='normal':
  dv[8]=1
  dw=[-86158993446*pow(150133,-1,q)%q]+[0]*11
 else: dw=w
 def setpoint(v,w):
  m.v=v;m.f=monad(v);m.p=shape(w)
 setpoint(v,w)
 H=frame(m.syz(),q)
 key=(0,0,(0,0,0,0,3,3,3))
 assert len(H)==933 and key not in H
 def back(rows,init):
  cov=init.copy()
  for k,r in reversed(list(rows.items())):
   cov[k]=-sum(t*cov.get(x,0) for x,t in r.items())%q
  return cov
 ell=back(H,{key:1})
 dot=lambda l,r:sum(l.get(x,0)*a for x,a in r.items())%q
 raw=list(m.syz())
 setpoint(dv,dw)
 drows=list(m.syz())
 setpoint(v,w)
 tag=(-1,0,())
 J=frame(({**r,tag:dot(ell,dr)} for r,dr in zip(raw,drows,strict=True)),q)
 assert list(J)==list(H)
 de=back(J,{tag:1})
 assert all(dot(ell,r)==0 and (dot(ell,dr)+dot(de,r))%q==0 for r,dr in zip(raw,drows))
 R=m.liftframe()
 P=dict(zip(m.labels(),relations(2,v,shape(w)),strict=True))
 dP=dict(zip(m.labels(),relations(2,dv,shape(dw)),strict=True))
 def solve(rhs):
  a=reduce({(i,0,n):t for (i,n),t in rhs.items()},R,q)
  assert all(i<0 for i,j,n in a)
  return {(j,n[0],n[1:]):-t%q for (_,j,n),t in a.items()}
 def apply(B,u):
  y={}
  for l,t in u.items():add(y,B[l],t,q)
  return y
 def pair(A,B):
  y=eff(A,B,{},q)
  u=solve(y)
  assert apply(P,u)==y
  du=solve({k:-t%q for k,t in apply(dP,u).items()})
  test=apply(P,du);add(test,apply(dP,u),1,q)
  assert not test
  return u,du
 def evalc(u,r,l):
  return sum(t*s*l.get(m.coin(j,i+h,mul(a,b)),0)
   for (j,i,a),t in u.items() if j>=0 for (h,b),s in r.items())%q
 _,T=sectors(1,v,None,q)
 Q,u,d,L,e,N=fields(T)
 for name,X,Y,Z in [('uude',u,d,e),('uddN',d,u,N)]:
  A={(i,j):pair(a,b) for i,a in enumerate(X) for j,b in enumerate(Y)}
  B={(i,j):pair(a,b) for i,a in enumerate(X) for j,b in enumerate(Z)}
  def channel(pair,r):
   u,du=pair
   return evalc(u,r,ell),(evalc(du,r,ell)+evalc(u,r,de))%q
  rows=[]
  for i,k in combinations(range(3),2):
   row=[]
   for j,l in product(range(3),repeat=2):
    x,dx=channel(A[i,j],eff(X[k],Z[l],{},q))
    y,dy=channel(B[i,l],eff(X[k],Y[j],{},q))
    assert x==y
    row.append((dx-dy)%q)
   writer.writerow([mode,q,name,i,k,*row])
   rows.append(row)
  rank=len(frame((dict(enumerate(r)) for r in rows),q))
  print(mode,q,name,'rank',rank,'nonzero',sum(bool(x) for r in rows for x in r),flush=True)
  if mode=='scale': assert rank==0
with open('jet.csv','w',newline='') as out:
 writer=csv.writer(out,lineterminator='\n')
 writer.writerow('direction p channel i k 00 01 02 10 11 12 20 21 22'.split())
 for q in (10009,10039):
  for mode in ('normal','scale'):score(q,mode,writer)
