"""One linear functional on the direct X quotient for all allowed embeddings."""
from direct import *
def sweep(q,out):
 m.q=q
 H=frame(m.syz(),q)
 assert len(H)==933
 key=(0,0,(0,0,0,0,3,3,3))
 assert key not in H
 cov={key:1}
 for k,r in reversed(list(H.items())):
  cov[k]=-sum(t*cov.get(x,0) for x,t in r.items())%q
 val=lambda y:sum(t*cov.get(x,0) for x,t in y.items())%q
 assert not any(map(val,H.values()))
 R=m.liftframe()
 _,T=sectors(1,v,None,q)
 for h in [(0,1),(0,2)]:
  for t in product((1,2),range(3)):
   Q,u,d,L,e,N=fields(T,t,h)
   rs=[]
   for name,X,Y,Z in [('QQQL',Q,Q,L),('uude',u,d,e),('uddN',d,u,N)]:
    rows=[]
    for i,k in combinations(range(3),2):
     row=[]
     for j,l in product(range(3),repeat=2):
      a,b,c,g=X[i],Y[j],X[k],Z[l]
      s=(val(m.channel(a,b,c,g,R))-val(m.channel(a,g,c,b,R)))%q
      row.append(s)
     out.writerow([q,*h,*t,name,i,k,*row])
     rows.append(row)
    rs.append(len(frame((dict(enumerate(r)) for r in rows),q)))
   assert rs==([2,0,0] if t[1]==0 else [3,3,3])
   print(q,h,t,rs,flush=True)
with open('choices.csv','w',newline='') as out:
 f=csv.writer(out,lineterminator='\n')
 f.writerow('p ha hb ta tb op i k 00 01 02 10 11 12 20 21 22'.split())
 for q in [10009,10039]:sweep(q,f)
