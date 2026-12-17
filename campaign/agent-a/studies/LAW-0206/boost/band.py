"""Charge-even trace, order four. Adapted from LAW-0205/boost/band.py."""
from flint import acb as c,arb as r,acb_mat as M,ctx
from itertools import product,combinations_with_replacement
ctx.prec=240
xs=(-1,0,1)
qs=(-2,-1,1,2)
rows=[(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]
z0=sum((s+4*d)*(r(a)/64).expint(1)/3 for a,s,d in rows)
e2=16*r.pi()**2/z0
modes=list(product((0,1),(0,1)))
photons=list(product(qs,modes))
shells=[[ (x,y,h) for x,y in product(xs,repeat=2)
          for h in combinations_with_replacement(photons,l) if x+y+sum(k for k,m in h)==0 ] for l in range(3)]
def diag(v):
 d=M(len(v),len(v))
 for i,x in enumerate(v):d[i,i]=x
 return d
def star(a):return a.conjugate().transpose()
def tiny(a):
 for z in a.entries() if isinstance(a,M) else [c(a)]:
  assert z.contains(0) and abs(z)<r('1e-50'),z
def real(v):
 x=c(v)
 tiny(x.imag)
 return x.real
def tick(x):
 v=real(x)
 k=int((v*10**10).mid().floor().unique_fmpz())
 assert abs(v*10**10-k)<=1
 return k
def conjpar(l):
 S=shells[l]
 return M([[(-1)**l*int((y,x,w)==state) for state in S] for x,y,w in S])
par=[conjpar(l) for l in range(3)]
def odd(l):
 S=shells[l]
 return (diag([1]*len(S))-par[l]*((-1)**l))/2
U=M([[1/r(2).sqrt(),0],[0,1],[1/r(2).sqrt(),0]])
tiny(par[0]*U-U)
tiny(odd(0)*U)
tiny(star(U)*U-diag([1,1]))
def setup(P,h,legs,mu):
 z=r(P)/2
 charge=[i*e2.sqrt() for i in legs]
 e={i:(1+z*z+(i*h)**2).sqrt() for i in xs}
 gamma={i:e[i]/r(1+(i*h)**2).sqrt() for i in xs}
 u={i:(c((1+e[i])/((1+e[i])*2*e[i]).sqrt()), c(z,i*h)/((1+e[i])*2*e[i]).sqrt()) for i in xs}
 neg={i:(-b.conjugate(),a) for i,(a,b) in u.items()}
 for i in xs:
  a,b=u[i];v,t=neg[i]
  tiny(a.conjugate()*v+b.conjugate()*t)
  tiny(v+c(z,-i*h)*t+e[i]*v)
  tiny(c(z,i*h)*v-t+e[i]*t)
 def J(t,i,v,minus_t=False,minus_i=False):
  a,b=(neg if minus_t else u)[t]
  p,q=(neg if minus_i else u)[i]
  a=a.conjugate();b=b.conjugate()
  density=a*p+b*q
  jz=a*q+b*p
  jx=c(0,1)*(b*p-a*q)
  tiny(((-1 if minus_t else 1)*e[t]-(-1 if minus_i else 1)*e[i])*density-h*(t-i)*jx)
  return (density,jz)[v]*(gamma[t]*gamma[i]).sqrt().sqrt()
 def w(k,m):return ((h*k)**2+[mu,r(1)][m[0]]**2).sqrt()
 def g(a,i,t,m,mt=False,mi=False):
  # m=(mass index, polarization). 0 = density/longitudinal, 1 = z transverse
  j,pol=m
  c0=[mu,r(1)][j]/(h*abs(t-i)) if pol==0 else r(1)
  return -charge[a]*c0*J(t,i,pol,mt,mi)/((2*w(t-i,m)).sqrt()*(1 if j==0 else 4))
 mass=[{i:sum(abs(g(l,i,t,m))**2/(e[t]+w(i-t,m)-e[i]) for t in xs if i!=t for m in modes) for i in xs} for l in (0,1)]
 d,q,b=([e[x]+e[y]+sum(w(k,m) for k,m in occ) for x,y,occ in v] for v in shells)
 assert max(d)<min(q+b)
 def emit(l):
  G=M(len(shells[l+1]),len(shells[l]))
  for i,s in enumerate(shells[l]):
   for a in (0,1):
    for t,m in product(xs,modes):
     if s[a]==t:continue
     k=(s[a]-t,m)
     end=list(s);end[a]=t;end[2]=tuple(sorted(s[2]+(k,)))
     j=shells[l+1].index(tuple(end))
     G[j,i]=g(a,s[a],t,m)*r(end[2].count(k)).sqrt()
  return G
 def contact(l):
  H=diag([mass[0][x]+mass[1][y] for x,y,w in shells[l]])
  for i,(x,y,w) in enumerate(shells[l]):
   for j,(a,f,v) in enumerate(shells[l]):
    if w==v and i!=j:
     H[j,i]=r(17)/16*charge[0]*charge[1]*J(a,x,0)*J(f,y,0)/(h*(x-a))**2
  tiny(H-star(H))
  return H
 def seagull(l,omega):
  # 0 -> 2 or 1 -> 1. Each pair of signed modes labels an ordering
  # along the virtual negative-energy line. Normal order the photons.
  T=M(len(shells[2-l]),len(shells[l]))
  signs=[(1,1)] if l==0 else [(1,-1),(-1,1)]
  for col,s in enumerate(shells[l]):
   for leg in (0,1):
    i=s[leg]
    for mid in xs:
     if mid==i:continue
     for t in xs:
      if mid==t:continue
      for a,f in signs:
       for p,u in product(modes,repeat=2):
        k=(a*(i-mid),p);m=(f*(mid-t),u)
        if a<0 and k not in s[2] or f<0 and m not in s[2]:continue
        final=list(s)
        final[leg]=t
        final[2]=tuple(sorted(x for x,y in [(k,a),(m,f)] if y>0))
        row=shells[2-l].index(tuple(final))
        x=e[i]+e[mid]-omega*a*w(*k)
        y=e[t]+e[mid]+omega*f*w(*m)
        assert x>0 and y>0
        V=g(leg,mid,t,u,False,True)*g(leg,i,mid,p,True,False)
        T[row,col]+=V*(1/x+1/y)/2*r(1+int(not l and k==m)).sqrt()
  if l:tiny(T-star(T))
  return T
 A=emit(0);B=emit(1);C=contact(0);F=contact(1)
 S=seagull(0,1)
 T=seagull(1,1)
 O=-diag([1/(2*(e[x]+e[y])) for x,y,w in shells[1]])*odd(1)
 tiny(O-star(O))
 if legs==(1,-1):
  for i,j,mat in [(1,0,A),(2,1,B),(0,0,C),(1,1,F),(1,1,O)]+[(2,0,S),(1,1,T)]:
   tiny(par[i]*mat-mat*par[j])
  tiny(odd(1)*A*U-A*U)
   # Equal-radius Born check using both massive polarizations
  K=(2*h)**2
  Y=abs(J(1,-1,0))**2-abs(J(1,-1,1))**2
  a=[1/(d[0]-y) for y in q]
  little=C+star(A)*diag(a)*A
  tiny(little[0,2]+e2*Y*(1/(K+mu*mu)+1/(16*(K+1))))
 return d,q,b,A,B,C,F+T,S
def evaluate(mats,ct=None,even=True):
 d,q,b,A,B,C,F,S=mats
 if ct is not None and even:
  d=d[:2]
  A=A*U;C=star(U)*C*U;S=S*U;ct=star(U)*ct*U
 D=diag(d)
 def solve(R,T):
  Y=M(T)
  for i,di in enumerate(d):
   for a,ra in enumerate(R):Y[a,i]=T[a,i]/(di-ra)
  return Y
 L=solve(q,A)
 V=C+star(A)*L
 M2=solve(b,B*L+S)
 L3=solve(q,star(B)*M2+F*L-L*V)
 W=star(A)*L3+star(S)*M2
 if ct is None:
  tiny(V)
  tiny(W-diag([W[i,i] for i in range(3)]))
  return -W
 W=W+ct
 H=(V+star(V))/2
 born=(H*H).trace()
 all4=(V*V+2*D*W).trace()
 # Determinant check, repeated poles include derivative terms.
 def kernel(y):
  G=diag([1/(y-a) for a in q])
  R=[1/(y-a) for a in b]
  X=G*A
  Y=B*X+S
  return C+star(A)*X,-star(X)*X,ct+star(X)*F*X+star(Y)*M([[Y[j,i]*a for i in range(len(d))] for j,a in enumerate(R)])
 vals=[kernel(y) for y in d]
 contour=0
 for i,y in enumerate(d):
  K,der,N=vals[i]
  contour+=2*y*N[i,i]
  for j,x in enumerate(d):
   if i==j or not even and i+j==2:
    contour+=K[i,j]*K[j,i]+y*(der[i,j]*K[j,i]+K[i,j]*der[j,i])
   else:
    K2=vals[j][0]
    contour+=(y*K[i,j]*K[j,i]-x*K2[i,j]*K2[j,i])/(y-x)
 tiny(contour-all4)
 # Normalize the invariant graph by the positive square root of its Gramian.
 A2=star(L)*L/2
 A4=(star(L3)*L+star(L)*L3+star(M2)*M2-A2*A2)/2
 H2=V+A2*D-D*A2
 H4=W+A2*V-H2*A2+A4*D-D*A4
 tiny(H2-H)
 tiny(H4-star(H4))
 tiny((H2*H2+D*H4+H4*D).trace()-all4)
 return D,H2,H4

def band(P,h,mu):
 a,b,c0=[setup(P,h,g,mu) for g in [(1,0),(0,-1),(1,-1)]]
 v=evaluate(a);w=evaluate(b)
 tiny(v-w)
 return evaluate(c0,v+w)
