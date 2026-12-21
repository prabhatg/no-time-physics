"""Cover the projective exterior of |a| <= .8, |b| <= .15 with certified zero disks."""
from zeros import C,Q,R,A,E,scale,N,coef,pi,r0
# As in locus385.py, for the shorter series on a smaller annulus.
q=R(168)**2/(2*(N+1)*(N+2)*(N+3))*(R(N+4)/(N+2))**4
tail=sum(coef[n]*R(168)**(n+2)*(n+2)**3*(n+18)/(1-q) for n in (N,N+1))
assert q<1 and 240/scale<168 and (scale/r0).log()+pi<14 and tail<R('1e-80')
X=Q([0,1])
B=A;G=E
V0=[]
for i in range(4):V0.append((B,G));B=B.derivative()*X+G;G=G.derivative()*X
def roots(t,z):
 # Only proposes a center. All enclosures below are independent of these floats.
 u,v,w=t
 for _ in range(12):
  d,e,f,g=[complex(B(z)+z.log()*G(z))for B,G in V0]
  val=(u*d+v*e+w*f)
  if abs(val)<1.e-10:return complex(z)
  if abs(val)>1.e30:return 0.
  p=complex(z)*(1-val/(u*e+v*f+w*g))
  if abs(p)>230: return 0.
  z=C(p)
 return 0
def certify(z,r,params):
 assert z.imag>r and abs(z)+r<240 and abs(z)>6*r and abs(z)>8
 # Delta scaled to unit disk.
 x=Q([z,r])
 n=100
 p=r/abs(z)
 L=Q([z.log()]+[(-1)**(j+1)*(r/z)**j/j for j in range(1,n+1)])
 U=[]
 for a,e in V0[:3]:
  H=e(x)
  assert sum(abs(v) for v in H.coeffs())*p**(n+1)/(1-p)<R('1e-28')
  U.append(a(x)+L*H)
 P=[U[0]*u+U[1]*v+U[2]*w for u,v,w in params]
 # Same phase at all vertices. The real projection is affine, the error convex.
 phase=sum(p[1] for p in P)
 ratio=R(0)
 for p in P:
  den=(phase.conjugate()*p[1]).real
  if not den>0:return None
  rat=(abs(p[0])+sum(abs(v) for v in p.coeffs()[2:])+R('1e-26'))*abs(phase)/den
  if not rat<1:return None
  ratio=ratio.max(rat)
 return float(ratio)
def params(i,t,s):
 return (t,(-1)**(i&1)*R(4)/5,3*s/20) if i<2 else (t,4*s/5,(-1)**(i&1)*R(3)/20)
def cells(i,t,s,a,b,init=(),n=0):
 # Newton seeds and subdivision choices are heuristic, both closed children must pass.
 pts=[params(i,t+k*a,s+j*b) for k in (0,1) for j in (0,1)]
 v=list(map(float,params(i,t+a/2,s+b/2)))
 initial=list(init)+[C(-x,y) for x,y in [(35,10),(23,8),(50,38),(42,18),(15,10),(60,6),(80,10),(70,85),(10,75),(85,75),(45,65),(140,90),(110,110),(80,140),(110,75),(160,78)]]
 if i>=2 and v[0]<.001 and .2<((-1)**i)*v[1]<.45:
  if .296<((-1)**i)*v[1]<.31 and v[0]<.00004:initial=[C(-160,78)]+initial
  else:initial=[C(-90,75),C(-65,80)]+initial
 tried=set()
 nxt=()
 for seed in initial:
  y=roots(v,seed)
  if abs(y)>220 or y.imag<1.5:continue
  z=C(round(y.real,6),round(y.imag,6))
  if (round(y.real,1),round(y.imag,1)) in tried:continue
  tried.add((round(y.real,1),round(y.imag,1)))
  if not nxt:nxt=(z,)
  r=R(round(min(.9*y.imag,abs(y)/6.1,6 if n<31 else 2),5))
  d,e,f,g=[complex(B(z)+z.log()*G(z))for B,G in V0]
  D0=abs(float(a)*d)
  D1=abs(float(b)*(.15*f if i<2 else .8*e))
  if len(tried)==1:split=D0>D1
  if max(D0,D1) > 2*abs((v[0]*e+v[1]*f+v[2]*g)/complex(z))*float(r):break
  val=certify(z,r,pts)
  if val:
   yield i,float(t),float(s),float(a),float(b),float(z.real),float(z.imag),float(r),val
   return
  if n<8:break
 assert n<50,(i,t,s,a,b,tried)
 if (not split if tried else a*2<b):
  for j in (0,1):yield from cells(i,t,s+j*b/2,a,b/2,nxt,n+1)
 else:
  for j in (0,1):yield from cells(i,t+j*a/2,s,a/2,b,nxt,n+1)
if __name__=='__main__':
 for i in range(4):
  rows=list(cells(i,R(0),R(-1),R(1),R(2)))
  assert sum(R(a)*R(b) for _,_,_,a,b,*rest in rows)==2
  print(i,len(rows),'%.7g'%max(row[-1] for row in rows),flush=True)
  with open('certificates.tsv','a' if i else 'w') as out:
   for row in rows:print(*row[:-1],'%.7g'%row[-1],file=out,sep='\t')
