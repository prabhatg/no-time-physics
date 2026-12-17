from quartic import *
def id4(i,m):
 return i,orbit(m)[0]
def ambient():
 target=[(i,m) for i in range(5) for m in M(1+i,1+i) if deg(m)[1]==0 and m==orbit(m)[0]]
 rels=[]
 for j in (0,3):
  for i in range(4):
   for m in M(i+(j<3),i+(j>=3)):
    if deg(m)[1]==0:
     r={}
     for h,b in enumerate(f[j]):
      for n,t in b.items():add1(r,id4(i+h,mul(m,n)),t)
     rels.append(r)
 H=frame(rels,q)
 print(len(rels),len(H),len(target))
 assert len(H)==len(target)-1
 return H
def defect(a,b,R):
 y=eff(a,b,{},q)
 z=reduce({(i,0,m):t for (i,m),t in y.items()},R,q)
 assert all(i<0 for i,j,m in z)
 return {(im[0],im[1:]):-t%q for (_,j,im),t in z.items() if j<0}
def residue(a,b,c,d,R,H):
 y=eff(defect(a,b,R),eff(c,d,{},q),{},q)
 z={}
 for (i,m),t in y.items():
  assert deg(m)[1]==0
  add1(z,id4(i,m),t)
 rem=reduce(z,H,q)
 return next(iter(rem.values()),0)
def residueTest():
 H=ambient();R=liftframe()
 A,B=sectors(1,v,None,q)
 Q,u,d,L,e,N=map(lambda a:B[(-a[0]%3,-a[1]%3)],[(2,1),(2,2),(0,2),(0,0),(2,0),(1,0)])
 out=[]
 for x,y,z,t in [(Q,Q,Q,L),(u,d,u,e)]:
  C={}
  for i,j,k,l in product(range(3),repeat=4):
   a,b,c,g=x[i],y[j],z[k],t[l]
   C[i,j,k,l]=residue(a,b,c,g,R,H)
   assert C[i,j,k,l]==residue(c,g,a,b,R,H)
  D={r:(v-C[r[2],r[1],r[0],r[3]])%q for r,v in C.items()}
  J=[[C[i,j,k,l] for k,l in product(range(3),repeat=2)] for i,j in product(range(3),repeat=2)]
  rank=len(frame([dict(enumerate(r)) for r in J],q))
  assert rank==1
  print('factorized channel',rank)
  for coeff in [J[0],[r[0] for r in J]]:
   d=len(frame([dict(enumerate(coeff[i:i+3])) for i in range(0,9,3)],q))
   print('flavor rank',d)
   assert d==3
  print('left',J[0],'right',[r[0] for r in J])
  out.append(D[0,0,1,0])
  print('differences',D[0,0,1,0],sum(bool(v) for v in D.values()))
 return out
if __name__=="__main__":
 a,b=direct()
 c,d=residueTest()
 assert c and d
 print("direct quotient residual supports",len(a),len(b))
 rr=d*pow(c,-1,q)%q
 add(b,a,-rr,q)
 assert not b
 print("matching ratio",rr)
