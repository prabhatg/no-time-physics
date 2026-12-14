"""Mixed shear trace via the simple pole on the reducible graph divisor."""
from geometry import v,w
from bench import shape,monad
from flint import nmod_poly as poly,nmod_mat as mat
from itertools import combinations_with_replacement as cw,product
import json,csv
def compute(p,wr):
 data=json.load(open('lines.json'))['x'+str(p)]
 F,a,b,c,d,Jac=[poly(data[k],p) for k in ['F','a','b','c','d','J']]
 O=poly([],p); L=poly([1],p)
 def mul(x,y):return x*y%F
 def prod(seq):
  h=L
  for x in seq:h=mul(h,x)
  return h
 def inv(x):
  g,h,_=x.xgcd(F)
  assert g==1,('nonunit',g.degree())
  return h%F
 def tr(x):return int(mul(x,F.derivative())[188])
 def plus(a,b):
  return [x+y for x,y in zip(a+[O]*max(0,len(b)-len(a)),b+[O]*max(0,len(a)-len(b)))]
 def times(*seq):
  r=[L]
  for g in seq:
   a=[O]*(len(r)+len(g)-1)
   for i,x in enumerate(r):
    for j,y in enumerate(g):a[i+j]=a[i+j]+mul(x,y)
   r=a
  return r
 def addvec(x,y):return [u+v for u,v in zip(x,y)]
 def lag(n):
  M=mat([[pow(i,j,p) for j in range(n)] for i in range(n)],p).inv()
  return lambda vals:[sum((int(M[i,j])*y for j,y in enumerate(vals)),O) for i in range(n)]
 # Remaining equations at the node on the spectator cubic.
 X=[[O,L],[L],[b,a]]
 Y=[L,c,d]
 V=[[O],[L],[O,L]]
 from itertools import combinations
 G=[[[O] for j in range(k+1)] for k in range(4)]
 for m,val in shape(w).items():
  xx=times(*[X[i] for i in m[:3]])
  for k in range(4):
   for C in combinations((3,4,5),k):
    yy=times(*[V[m[j]-3] if j in C else [Y[m[j]-3]] for j in (3,4,5)])
    for j,z in enumerate(yy):G[k][j]=plus(G[k][j],[mul(t,z)*val for t in xx])
 assert not any(G[0][0])
 A,B=G[1]; negA=[-x for x in A]
 def homogenize(h):
  n=len(h)-1
  res=[O]
  for j,coeff in enumerate(h):
   res=plus(res,times(coeff,*([B]*(n-j)+[negA]*j)))
  return res
 q=homogenize(G[2]); g=homogenize(G[3])
 assert len(q)==10
 q=[mul(x,inv(q[9])) for x in q]
 lead=homogenize(G[2])[9]
 def rem(x):
  t=x.copy()
  while len(t)>9:
   z=t.pop()
   for j in range(9):t[len(t)-9+j]-=mul(q[j],z)
  return t+[O]*(9-len(t))
 def invert(h):
  cols=[rem([O]*j+h) for j in range(9)]
  M=[[cols[j][i] for j in range(9)]+[L if i==0 else O] for i in range(9)]
  for k in range(9):
   u=inv(M[k][k])
   M[k]=[mul(u,x) for x in M[k]]
   for i in range(9):
    if i!=k:M[i]=[x-mul(M[i][k],y) for x,y in zip(M[i],M[k])]
  ans=[r[9] for r in M]
  assert rem(times(ans,h))==[L]+8*[O]
  return ans
 invert(B)
 invert([i*z for i,z in enumerate(q) if i])
 gi=invert(g)
 print(p,'unit B, leading coefficient, discriminant and remaining cubic for 189 x 9 flags',flush=True)
 # Raw determinant in parametrized coordinates. Keep z^0, z^1, z^2.
 def zprod(x,y):
  return [sum((mul(x[j],y[i-j]) for j in range(i+1)),O) for i in range(3)]
 def det2(rows):
  t={0:[L,O,O]}
  for row in rows:
   new={}
   for mask,x in t.items():
    for j,col in enumerate(row):
     if mask>>j&1 or not any(col):continue
     k=mask+(1<<j)
     z=zprod(x,col)
     if (mask>>(j+1)).bit_count()%2:z=[-r for r in z]
     new[k]=addvec(new.get(k,[O]*3),z)
   t=new
  return t[63]
 def raw(h,l,s):
  # images of r and t on x, then y. Columns first in cyclic order 0,2,1.
  X0=[L,O,a];N=[L*h,L,a*h+b];R=[O,L,L*l]
  vv=v[:]
  for j in range(2,5):vv[j]+=s
  Z=[(x,y,0) for x,y in zip(X0,N)]+[(x,y,1) for x,y in zip(Y,R)]
  def binary(f,n):
   ret=[[O]*3 for i in range(n+1)]
   for m,t in f.items():
    for bits in product((0,1),repeat=n):
     k=sum(Z[i][2]*l for i,l in zip(m,bits))
     if k<=2:ret[sum(bits)][k]+=t*prod(Z[i][l] for i,l in zip(m,bits))
   return ret
  return det2(list(zip(*[binary(a,1)+binary(b,3) for a,b in monad(vv)])))
 vals=[[],[]]
 for i in range(5):
  r=[[],[]]
  for j in range(4):
   f,g0,h=[raw(i,j,t) for t in (1,0,-1)]
   assert f[:2]==g0[:2]==h[:2] and f[0]==O
   for k,z in enumerate([f[2]-h[2],f[2]+h[2]-2*g0[2]]):
    r[k].append(z*pow(2,-1,p))
  for k in range(2):
   pol=lag(4)(r[k])
   assert not pol[3]
   vals[k].append(pol[:3])
 def vec(z):return [int(z[i]) for i in range(189)]
 # Each boundary weight spans x_node^4 y_point^4 Lx^2 Ly^2.
 def power(v,n):
  return [prod(v[i] for i in inds) for inds in cw(range(len(v)),n)]
 external=[mul(x,y) for x in power(Y,4) for y in power([-a,-b,L],2)]
 du=inv(mul(lead,Jac))
 # [m^8] integral after multiplying by homogeneous y numerator. Units checked above.
 def kernel(i):
  # polynomial L_y = (l*c-d,-l,1). Substitute l=-A/B homogeneously.
  line=[plus([mul(c,x) for x in negA],[-mul(d,x) for x in B]),A,B]
  components=[rem(times(line[k],line[j])) for k,j in cw(range(3),2)]
  qcoeff=[lag(5)([v[j] for v in vals[i]]) for j in range(3)]
  assert all(not z[4] for z in qcoeff)
  phi=rem(times(homogenize(qcoeff),gi))
  nodes=[rem(times(*[X[j] for j in ix])) for ix in cw(range(3),4)]
  rows=[]
  for n in nodes:
   x=rem(times(n,phi))
   for e in components:rows.append(mul(du,rem(times(x,e))[8]))
  return rows
 # trace(x*y) = convolution against the sequence trace(z^k).
 moments=[]; t=F.derivative()
 for i in range(377):
  moments.append(int(t[188]))
  t=t*poly([0,1],p)%F
 trace=mat([moments[i:i+189] for i in range(189)],p)
 assert tr(L)==moments[0]==189
 ext=trace*mat([vec(z) for z in external],p).transpose()
 answers=[]
 for k in range(2):
  rows=kernel(k)
  result=mat([vec(z) for z in rows],p)*ext
  nonzero=sum(int(v)!=0 for v in result.entries())
  print(p,'power',k+1,'nonzero',nonzero,'of 8100','matrix rank',result.rank(),flush=True)
  answers.append(result)
  for i in range(90):wr.writerow([p,k+1,i]+[int(result[i,j]) for j in range(90)])
 R=mat([list(t.entries()) for t in answers],p)
 print(p,'joint functional rank',R.rank())
 for i,j in product(range(90),repeat=2):
  v0,v1=[int(z[i,j]) for z in answers]
  if v0 or v1:
   print('example',i,j,v0,v1);break
if __name__=='__main__':
 with open('mixedtraces.csv','w',newline='') as f:
  wr=csv.writer(f,lineterminator='\n')
  for p in (10009,10039):compute(p,wr)
