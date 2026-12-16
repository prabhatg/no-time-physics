from inverse import *
# Variable t is squared mass. Integrate against log t, except singular endpoint slivers.
T=list(stressrows(5,M,G))
assert all(a.overlaps(t) and b.overlaps(u) for (a,b,_,_),(t,u,_,_) in zip(R,T))
def count(s,rr):
 a,u,c,d=R[rr]
 r=1-a/s
 z=r.sqrt()
 j=z*(c+d*r)
 k=z*r*(T[rr][2]+T[rr][3]*r)
 return j,k
def setup():
 out=[]
 for a,b,c,d in R:
  y=(1-a/b).sqrt()
  L=y.atanh()
  out.append((a,b,c,d,y,L,at0(a,b,c,d)))
 return out
data=setup()
def cell(s,active):
 U=A(0);J=A(0);K=A(0)
 for i,(a,b,c,d,y,L,z) in enumerate(data):
  if i in active:
   v,w=count(s,i)
   J+=v;K+=w
  if s<a/100:
   # kernel enclosure 1/(1-s/t) through quadratic remainder
   e=s*moment(R[i])
   U+=z+e*A(1).union(1/(1-s/a))
  elif s<a:
   U+=value(s.lower(),R[i]).union(value(s.upper(),R[i]))
  else:
   assert s>a and (s<b or s>b),(s,a,b)
   k=(1-a/s).sqrt()
   j=2*L+k*(abs(b-s)*a/(b*s*(y+k)**2)).log()
   U+=c*j+d*((1-a/s)*j+(a/s)*2*(L-y))
 assert J>0,(s,active,J)
 return J,K,(1+s*U/m0)**2+(pi*s*J/m0)**2
def sub(a,b,active,n):
 # logarithmic for many decades, linear with endpoint grading on compact bands
 if b/a>2:
  m=max(n,350) if b>A("1e-8") else 350
  grid=[a*((b/a).log()*i/m).exp().mid() for i in range(1,m)]
 else:
  m=n
  grid=[a+(b-a)*A(i)**2/(A(i)**2+(m-i)**2) for i in range(1,m)]
 pts=[a]+grid+[b]
 for l,u in zip(pts,pts[1:]):
  def cover(L,U):
   if (U-L)*10>min(U-a,b-L,L) and U-L>L*A("1e-10"):
    r=(L+U)/2
    yield from cover(L,r)
    yield from cover(r,U)
   else:yield L,U,active
  yield from cover(l,u)
def slivers():
 # cluster thresholds and endpoints and discard very narrow intervals around them
 intervals=sorted([((x*(1-A('1e-10'))).mid(),(x*(1+A('1e-10'))).mid()) for r in R for x in r[:2]],key=lambda t:float(t[0]))
 merged=[]
 for l,u in intervals:
  if not merged or l>merged[-1][1]:
   merged.append([l,u])
  else:merged[-1][1]=max(u,merged[-1][1])
 return merged
def cells(n):
 seg=slivers()
 for (_,l),(u,_) in zip(seg,seg[1:]):
  aa=[i for i,(a,b,_,_) in enumerate(R) if a<l and b>u]
  if aa:
   if l<A("1e-9")<u:
    yield from sub(l,A("1e-9"),aa,n)
    yield from sub(A("1e-9"),u,aa,n*6)
   else:yield from sub(l,u,aa,n)
def integrate(n):
 intervals=[]
 floor=A(0)
 for l,u,active in cells(n):
  s=l.union(u)
  J,K,H=cell(s,active)
  if not H>0:
   # complex modulus has a strictly positive imaginary contribution
   H=H.max((pi*s*J/m0)**2)
  assert H>0
  h=(1/H).min(A(1))
  bound=min((count(s,i)[1]/count(s,i)[0]).lower() for i in active)
  floor+=(u-l)*J*(1-h).max(A(0))*bound
  intervals.append((s,(u-l)*J*h,(u-l)*K*h,(u-l)*J*(1-h)))
 for l,u in slivers():
  # ∑J≤sum(c+max(0,d)), ∑T≤sum(c+max(0,d)), with no pole of h
  s=l.union(u)
  J=sum(r[2]+r[3].max(A(0)) for r in R)
  K=sum(r[2]+r[3].max(A(0)) for r in T)
  intervals.append((s,(u-l)*A(0).union(J),(u-l)*A(0).union(K),(u-l)*A(0).union(J)))
 pr("row dependent minimum stress loss fraction",floor/B)
 return intervals
def report(n):
 I=integrate(n)
 J=Z-sum(d/s for s,j,k,d in I)
 G0=P+sum(k for s,j,k,d in I)
 rate=P/2+sum(k*s for s,j,k,d in I)
 C0=sum(j for s,j,k,d in I)
 C1=sum(j*s for s,j,k,d in I)
 print('n cells',n,len(I))
 for label,val in zip(['J','B','rate'],[1-J/Z,1-G0/B,1-rate/lum(5,M,G)]):
  pr(label+' loss endpoints',val.lower(),val.upper())
 pr('retained M0 M1 and pi² M1/M0²',C0,C1,pi*pi*C1/C0**2)
 for p in [200*GeV,A('.5'),A(1),A(2)]:
  Q=p*p
  x=1/charge(5,M,G,Q,True) if p<201*GeV else current(Q,R)
  y=x/(1-Q*x*c0)
  x0=x-sum(d/(s+Q) for s,j,k,d in I)/Z
  pr('momentum, retained, residual',p,x0,y-x0)
 def gate(p):
  Q=p**2
  return P*Q*(4*((1+Q)/Q).log()-4*((1+4*Q)/(4*Q)).log())+sum(k*12*Q**2/((s+Q)*(s+4*Q)) for s,j,k,d in I)-G0/20
 l=A('.01');u=A('.3')
 for _ in range(16):
  x=(l+u)/2
  a=gate(x)
  if a<0:l=x
  else:u=x
 low=l
 l=A('.01');u=A('.3')
 for _ in range(16):
  x=(l+u)/2
  a=gate(x)
  if a>0:u=x
  else:l=x
 l=low
 assert gate(l)<0<gate(u)
 k=l.union(u)
 mp=(G0/(2*pi)).sqrt()
 ca=A('.0652038379215')*rate.sqrt().sqrt()
 pr('paired, causal in old MP',k/MP,ca/MP)
 pr('paired, causal in new MP, ratio',k/mp,ca/mp,ca/k)
 pr('ratio bracket',(ca/k).lower(),(ca/k).upper())
if __name__=='__main__':
 report(90)
 report(1800)
