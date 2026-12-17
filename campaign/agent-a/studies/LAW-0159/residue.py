"""Rational univariate representation of every axis line and residue sums."""
from axis import *
from flint import nmod_mat as mat,nmod_poly as poly
from itertools import permutations
from random import Random
import json,csv,re
def compute(axis,p,wr):
 out=singular(script(axis,p)+'''
short=0; ideal B=kbase(J); int i; int j;
for(i=1;i<=size(B);i++){print(B[i]);}
for(j=1;j<=4;j++){for(i=1;i<=size(B);i++){print(reduce(var(j)*B[i],J));}}
''')
 n=189
 assert out[:11]==['1']*8+['189','1','1'] and len(out)==11+5*n
 basis=out[11:11+n]
 def col(expr):
  tab={}
  for term in expr.replace('-','+-').split('+'):
   if not term:continue
   sign=-1 if term.startswith('-') else 1
   term=term.lstrip('-')
   scale,_,m=term.partition('*')
   if scale.isdigit():k=sign*int(scale)
   else:m=term;k=sign
   tab[m or '1']=k%p
  return [tab.get(m,0) for m in basis]
 A=[mat([col(e) for e in out[11+i*n:11+(i+1)*n]],p) for i in range(1,5)]
 I=mat([col('1')],p)
 rand=Random(159)
 for trial in range(50):
  l=[rand.randint(1,p-1) for i in range(4)]
  L=sum([a*b for a,b in zip(A,l)],A[0]*0)
  rows=[I]
  for i in range(n): rows.append(rows[-1]*L)
  S=mat([r.entries() for r in rows[:-1]],p)
  if S.rank()==n:break
 else:raise ValueError("no separating form")
 inv=S.inv()
 def coeff(r):return [int(k) for k in (r*inv).entries()]
 F=poly([-k for k in coeff(rows[-1])]+[1],p)
 assert F.gcd(F.derivative())==1
 V=[poly(coeff(I*T),p) for T in A]
 assert sum((l[i]*V[i] for i in range(4)),poly([],p))==poly([0,1],p)
 one=poly([1],p)
 def ev(expr):
  y=poly([],p)
  for ex,b in s.Poly(expr,*variables).terms():
   t=one*(int(b)%p)
   for x,k in zip(V,ex):t=(t*pow(x,k,F))%F
   y+=t
  return y
 r,f=chart(axis)
 assert all(ev(k)==0 for k in r)
 pf=ev(f)
 D=[[ev(g.diff(x)) for x in variables] for g in r]
 Jac=poly([],p)
 for order in permutations(range(4)):
  t=one*(-1)**sum(i>j for a,i in enumerate(order) for j in order[a+1:])
  for i,j in enumerate(order):t=t*D[i][j]%F
  Jac+=t
 assert Jac.gcd(F)==pf.gcd(F)==1
 y=pf*Jac.xgcd(F)[1]%F
 def tr(z):return int(((z*F.derivative())%F)[n-1])
 assert tr(one)==n
 def powers(i,j):
  for m in range(i+1):
   for k in range(i+1-m):
    for r in range(j+1):
     for t in range(j+1-r):yield (m,k,r,t)
 def multiply(z,E):
  for i,k in enumerate(E): z=z*pow(V[i],k,F)%F
  return z
 vals=[tr(multiply(y,E)) for E in powers(2,4)]
 assert len(vals)==90 and not any(vals)
 ctrl=[]
 for E in powers(3,5):
  a=tr(multiply(y,E))
  wr.writerow([axis,p,*E,int(sum(E[:2])<=2 and sum(E[2:])<=4),a])
  if a:ctrl.append((E,a))
 assert ctrl
 print(axis,p,'basis',n,'separator',l,'trial',trial,'units Pf,J','residue zeros',len(vals),'outside nonzero',len(ctrl),'example',ctrl[0],flush=True)
 return dict(l=l,**{k:list(map(int,h.coeffs())) for k,h in zip(['F','a','b','c','d','Pf','J','ratio'],[F,*V,pf,Jac,y])})
if __name__=='__main__':
 with open('traces.csv','w',newline='') as f:
  wr=csv.writer(f,lineterminator='\n')
  wr.writerow('axis prime a b c d global residue'.split())
  data={a+str(p):compute(a,p,wr) for a in 'xy' for p in (10009,10039)}
 with open('lines.json','w') as f:json.dump(data,f,sort_keys=True,indent=1)
