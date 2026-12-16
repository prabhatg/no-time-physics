"""Finite strip. Every printed real is enclosed between the displayed integer and its successor in 1e-12 units."""
from flint import acb as c,arb as r,acb_mat as M,ctx
from itertools import product,combinations_with_replacement
from wave import factor
xs=(-1,0,1)
qs=(-2,-1,1,2)
shells=[[ (x,y,h) for x,y in product(xs,repeat=2)
          for h in combinations_with_replacement(qs,l) if x+y+sum(h)==0 ] for l in range(3)]
n,m,h=map(len,shells)
def diag(v):
 d=M(len(v),len(v))
 for i,x in enumerate(v):d[i,i]=x
 return d
def star(a):return a.conjugate().transpose()
def tiny(a):
 for z in a.entries() if isinstance(a,M) else [c(a)]:
  assert z.contains(0) and abs(z)<r('1e-40'),z
def real(v):
 x=c(v)
 tiny(x.imag)
 return x.real
def tick(x):
 a=real(x)*10**12
 if a.contains(0):tiny(x);return 'zero'
 return int(a.floor().unique_fmpz())
def run(P,legs,ct=None):
 z=r(P)/2
 charge=[i*(r(1)/8).sqrt() for i in legs]
 e={i:(1+z*z+(i*spacing)**2).sqrt() for i in xs}
 gamma={i:e[i]/r(1+(i*spacing)**2).sqrt() for i in xs}
 u={i:((1+e[i])/((1+e[i])*2*e[i]).sqrt(), c(z,i*spacing)/((1+e[i])*2*e[i]).sqrt()) for i in xs}
 def J(t,i,v):
  # t final, i initial, v=0 density or 1 transverse alpha_x in Pauli space
  return sum(c(u[t][b]).conjugate()*u[i][b^v] for b in (0,1))*(gamma[t]*gamma[i]).sqrt().sqrt()
 def g(a,i,t):
  return -charge[a]*J(t,i,1)/r(2*spacing*abs(t-i)).sqrt()
 mass=[]
 for l in (0,1):
  mass.append({i:sum(abs(g(l,i,t))**2/(e[t]+spacing*abs(i-t)-e[i]) for t in xs if i!=t) for i in xs})
 d,q,b=([e[x]+e[y]+spacing*sum(map(abs,w)) for x,y,w in v] for v in shells)
 assert max(d)<min(q+b)
 D=diag(d)
 def emit(l):
  G=M(len(shells[l+1]),len(shells[l]))
  for i,s in enumerate(shells[l]):
   for a in (0,1):
    for t in xs:
     if s[a]==t:continue
     k=s[a]-t
     end=list(s);end[a]=t;end[2]=tuple(sorted(s[2]+(k,)))
     j=shells[l+1].index(tuple(end))
     G[j,i]=g(a,s[a],t)*r(end[2].count(k)).sqrt()
  return G
 def contact(l):
  H=diag([mass[0][x]+mass[1][y] for x,y,w in shells[l]])
  for i,(x,y,w) in enumerate(shells[l]):
   for j,(a,f,v) in enumerate(shells[l]):
    if w==v and i!=j:
     K=(spacing*(x-a))**2
     v=K-(e[x]-e[a])*(e[x]-e[a])
     u=K-(e[y]-e[f])*(e[y]-e[f])
     tiny(v-u)
     G=charge[0]*charge[1]*J(a,x,0)*J(f,y,0)/K
     born=G-charge[0]*charge[1]*J(a,x,1)*J(f,y,1)*(1/v+1/u)/2
     H[j,i]=G+(factor(length,K if static else (u+v)/2)-1)*born
  tiny(H-star(H))
  return H
 def solve(R,T):
  F=M(T)
  for i,di in enumerate(d):
   for a,ra in enumerate(R): F[a,i]=T[a,i]/(di-ra)
  return F
 A=emit(0);B=emit(1)
 C=contact(0);F=contact(1)
 L=solve(q,A)
 V=C+star(A)*L
 U=(V+star(V))/2
 for i in range(n):
  tiny(V[i,i])
  for j in range(n):
   if j==i:continue
   x=shells[0][i][0];y=shells[0][j][0]
   born=charge[0]*charge[1]*(abs(J(x,y,0))**2/(spacing*(x-y))**2-abs(J(x,y,1))**2/((spacing*(x-y))**2-(e[x]-e[y])*(e[x]-e[y])))
   Q=(spacing*(x-y))**2
   if not static:Q-=(e[x]-e[y])*(e[x]-e[y])
   tiny(U[i,j]-factor(length,Q)*born)
 # order g^4 pieces before final one-body matching
 def close(Z):return star(A)*solve(q,Z)
 inst=close(F*L)
 fold=close(-L*V)
 simultaneous=close(star(B)*solve(b,B*L))
 total=inst+fold+simultaneous
 if ct is None:
  for i in range(n):
   for j in range(n):
    tiny(V[i,j])
    if i!=j:tiny(total[i,j])
  return -total
 def tr(W):return 2*(D*W).trace()
 base=(U*U).trace()
 pieces=[(V*V).trace()-base,tr(inst),tr(fold),tr(simultaneous),tr(ct)]
 all4=base+sum(pieces)
 # independent log determinant residue, in particular derivative of the intermediate resolvent
 def kernel(y):
  G=diag([1/(y-a) for a in q])
  R=diag([1/(y-a) for a in b])
  T=G*A
  return C+star(A)*T,-star(T)*T,ct+star(T)*(F+star(B)*R*B)*T
 vals=[kernel(y) for y in d]
 contour=0
 for i,y in enumerate(d):
  H,der,N=vals[i]
  contour+=2*y*N[i,i]
  for j,x in enumerate(d):
   if i==j or i+j==2:
    contour+=H[i,j]*H[j,i]+y*(der[i,j]*H[j,i]+H[i,j]*der[j,i])
   else:
    H2=vals[j][0]
    contour+=(y*H[i,j]*H[j,i]-x*H2[i,j]*H2[j,i])/(y-x)
 tiny(contour-all4)
 # Expand A B B* A* as ordered single-photon vertices. Each photon label has
 # two possible partners for its contraction if momenta coincide.
 classes={k:c(0) for k in ['cross','ladder','other']}
 counts=dict.fromkeys(classes,0)
 def paths(s,a,blegs,w,wt):
  r0=len(blegs)
  if r0==4:
   if a!=s:return
   pairs=[(l,j) for _,l,j in w]
   if any(l==j for l,j in pairs):typ='other'
   elif blegs[0]!=blegs[1] or w[0][0]==1:typ='cross'
   else:typ='ladder'
   classes[typ]+=2*(e[s[0]]+e[s[1]])*wt
   counts[typ]+=1
   return
  x,y,ph=a
  for leg in [0,1]:
   choices=[(a[leg]-t,None) for t in xs if a[leg]!=t] if r0<2 else [(-k,tag) for k,tag,l in ph]
   for dk,tag in choices:
    t=a[leg]-dk
    if t not in xs:continue
    step=g(leg,a[leg],t)
    nxt=list(a);nxt[leg]=t
    if r0<2:
     nxt[2]=ph+((dk,r0,leg),)
     wn=w
    else:
     nxt[2]=tuple(row for row in ph if row[1]!=tag)
     wn=w+[(tag,next(l for k,j,l in ph if j==tag),leg)]
    if r0!=3:
     step/=e[s[0]]+e[s[1]]-e[nxt[0]]-e[nxt[1]]-spacing*sum(abs(k) for k,j,l in nxt[2])
    paths(s,tuple(nxt),blegs+[leg],wn,wt*step)
 for s in shells[0]:paths(s,s,[],[],c(1))
 tiny(sum(classes.values())-tr(simultaneous))
 born=D*U+U*D
 return born,base,all4,pieces,list(classes.values()),counts
def test(P):
 a=run(P,(1,0));b=run(P,(0,-1));tiny(a-b)
 tiny(run(P,(0,0)))
 return run(P,(1,-1),a+b)
if __name__=='__main__':
 print('nodes',n,m,h,'units 1e-12 lower endpoint unless zero')
 print('P BornSquare Trace4 Representation Instant Fold Two OneBodyCT Cross Ladder Other')
 for length,static in [(0,False)]+list(product([r(1)/2,1,2,4],[False,True])):
  print('length_x2,static',int(float(length)*2),int(static))
  for inv in [1,2]:
   spacing=r(1)/inv
   print('inverse spacing',inv)
   start=test(0)
   for P in range(4):
    o,v,t,p,k,counts=test(P) if P else start
    tiny(o[0,2]-start[0][0,2])
    print(P,*map(tick,[v,t]+p+k))
    if not P:
     print('path counts',counts,'shell',tick(o[0,2]))
     continue
    dv=v-start[1];dt=t-start[2];dy=dt-dv;dc=k[0]-start[4][0]
    assert abs(dv)>0
    assert all(real(a)<0 for a in (dv,dy,dt,dt-dc))
    assert abs(dt)>0
    assert abs(dt)*100>abs(dv)
    print('secondary pass',int(abs(dt)*100<=abs(dv)))
    print('P required supplied residual noCrossResidual ratio',P,*map(tick,[-dv,dy,dt,dt-dc,dy/(-dv)]))
