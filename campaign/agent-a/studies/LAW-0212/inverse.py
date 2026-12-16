from model import *
M,G,R,c0,W,m0,m1=inputs()
def uv(s):
 return sum(value(s,r) for r in R)
def den(s):
 return 1+s*uv(s)/m0
def slope(s,r):
 a,b,c,d=r
 y=(1-a/b).sqrt()
 if s<a:
  k=(a/s-1).sqrt()
  j=(y/k).atan()
  jp=a/(s*s*k)*(j-y*k/(k*k+y*y))
 else:
  assert s>b
  k=(1-a/s).sqrt()
  j=(y/k).atanh()
  jp=a/(s*s*k)*(-j+y*k/(k*k-y*y))
 jj=2*(y.atanh()-k*j)
 return (c+d*(1-a/s))*jp+d*a/s**2*(jj-2*(y.atanh()-y))
def roots():
 # gaps after the low continuum then the four nonfinal high rows
 assert all(r[0]<R[-1][1] and r[1]>R[5][0] for r in R[5:])
 assert all(R[-1][1]>r[1] for r in R[5:-1])
 for j,b in enumerate([R[-1][1]]+[r[1] for r in R[:4]]):
  a=R[j][0]
  assert a>b
  f=1+a*(value(a,R[j])+sum(value(a,r) for i,r in enumerate(R) if i!=j))/m0
  pr('gap start, end, F(end-)',b,a,f)
  if f<0:continue
  assert f>0
  l=b.mid();h=a.mid()
  for n in range(115):
   s=(l+h)/2
   if not (b<s<a):break
   z=den(s)
   if z<0:l=s
   elif z>0:h=s
   else:break
  assert b<l<h<a and den(l)<0<den(h)
  s=l.union(h)
  grad=(uv(s)+s*sum(slope(s,r) for r in R))/m0
  assert grad>0 and den(s).contains(0)
  w=1/(c0*s*grad)
  pr('inverse pole t, mass/MP, residue, soft fraction',s,s.sqrt()/MP,w,w/s)
  yield s,w
if __name__=='__main__':
 for r in R:pr('support',*r[:2])
 pairs=list(roots())
 pr('total poles, constant, cut soft, noncut',sum(w/s for s,w in pairs),1/W,1-1/W-sum(w/s for s,w in pairs),1/W+sum(w/s for s,w in pairs))
 for p in [200*GeV,A('.5'),A(1),A(2)]:
  Q=p*p
  X=current(Q,R) if p>GeV*201 else 1/charge(5,M,G,Q,True)
  F=1-c0*Q*X
  pp=sum(w/(s+Q) for s,w in pairs)
  pr('p X Y atoms continuum',p,X,X/F,pp,X/F-pp-1/W)
