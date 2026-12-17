"""Rebuild all projected quartic differences on X and compare up to a single scalar."""
from residue import *
import quartic as m
from screen import fields,ranks,v0
import csv
def run(q,w,tag,fout,control=False):
 m.q=q
 m.v=v0 if control else v
 m.f=monad(m.v)
 m.p=shape(w)
 U,T=sectors(1,m.v,None,q,True)
 A,B=sectors(2,m.v,m.p,q,True)
 h,t=((2,0),(2,1)) if control else ((0,1),(1,0))
 assert {a:len(b) for a,b in B.items() if b}=={h:1,tuple(-x%3 for x in h):1}
 assert ranks(T,A,q,t,h)[:4]==[3]*4
 print(tag,q,'Yukawa ranks',ranks(T,A,q,t,h)[:4])
 Q,u,d,L,e,N=fields(T,t,h)
 z=next(n for n in range(2,q) if pow(n,3,q)==1)
 if not control:
  def adapted(a):
   X=[{k:(x+y*z)%q for k,(x,y) in rep(i,a).items()} for i in range(3)]
   assert len(frame((reduce(x.copy(),U,q) for x in X),q))==3
   return X
  Q,L=adapted(2),adapted(0)
 H=frame(m.syz(),q)
 assert len(list(m.target()))-m.h4()-len(H)==1
 R=m.liftframe()
 key=None
 base=None
 for name,X,Y,Z in [('QQQL',Q,Q,L),('uude',u,d,e),('uddN',d,u,N)]:
  rows=[]
  for i,k in combinations(range(3),2):
   row=[]
   for j,l in product(range(3),repeat=2):
    a,b,c,g=X[i],Y[j],X[k],Z[l]
    y=m.channel(a,b,c,g,R)
    if not (i+j+k+l)%4:
     n=m.channel(c,g,a,b,R)
     add(n,y,-1,q);assert not reduce(n,H,q)
    add(y,m.channel(a,g,c,b,R),-1,q)
    y=reduce(y,H,q)
    if y and base is None:base=y.copy();key=min(y)
    val=y.get(key,0)
    if base:add(y,base,-val*pow(base[key],-1,q),q)
    assert not y
    row.append(val)
    fout.writerow([tag,q,name,i,k,j,l,val])
   rows.append(row)
  rank=len(frame((dict(enumerate(r)) for r in rows),q))
  print(name,rank,'nonzero',sum(bool(x) for r in rows for x in r))
  if control:assert rank==3
  elif name=='QQQL':
   assert rank==2
   red=lambda x:int(x.numerator)*pow(int(x.denominator),-1,q)%q
   predicted=[[(red(a)+red(b)*z)%q for a,b in r] for r in form(*compute())]
   factor=rows[1][2]*pow(predicted[1][2],-1,q)%q
   assert factor and rows==[[x*factor%q for x in r] for r in predicted]
   print('coordinate',key,'scale',factor,'QQQL',rows)
  else:assert rank==0
if __name__=='__main__':
 with open('direct.csv','w',newline='') as out:
  f=csv.writer(out,lineterminator='\n')
  f.writerow('shape p channel i k j l residue'.split())
  run(10009,[-3,2,6,8,4,9,2,4,-11,1,-9,-7],'LAW156',f,True)
  for q in (10009,10039):run(q,w,'main',f)
  run(10009,[-2,-1,1,1,1,2,2,2,0,0,-1,0],'rival',f)
