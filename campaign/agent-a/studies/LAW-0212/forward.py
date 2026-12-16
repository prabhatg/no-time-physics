from model import *
M,G,R,c0,W,m0,m1=inputs()
L=sum(moment(a) for a in R)*electron**2/Z
def excess(k):
 t=(k*electron)**2
 total=A(0)
 for a,u,c,d in R:
  if t<a*A("1e-6"):
   total+=moment((a,u,c,d))*t*A(1).union(a/(a+t))
  else:
   total+=at0(a,u,c,d)-value(-t,(a,u,c,d))
 delta=total/Z
 return delta/(1-delta)-c0*t
def primitive(t):
 return t*(2+4*t*t)/(1+4*t*t)**2
def angular(k,p,n):
 # angular integral / k; split off odd part exactly
 E=(1+p*p).sqrt()
 b=(k+2*p)/(E+(1+(k+p)**2).sqrt())
 if p==0:return 2/(E+(1+k*k).sqrt())*(2+4*b*b)/(1+4*b*b)**2*((3-1/(1+k*k).sqrt())/2)**2
 a=abs(k-2*p)/(E+(1+(k-p)**2).sqrt())
 def minus(t):
  w=t*t
  return (1-k*k*w*(1-w)/4)/E
 def f(t):
  r=E+k*t
  return primitive(t)*r*(2-t*t-minus(t)/r)**2
 def pair(t):
  return primitive(t)*2*t*((2-t*t)**2-minus(t)**2/(E*E-(k*t)**2))
 step=A(1)/n
 if k.mid()<2*p:
  width=(2-b*b-a*a)/(2*E)
  return (a*sum(pair(a*x) for x in bins[n])+width*sum(f(a+k*width*x) for x in bins[n]))*step/p
 # change variable back to cosine here to avoid subtraction of nearby endpoints
 def regular(x):
  u=(k-2*p+4*p*x)/(E+(1+(k-p)**2+4*k*p*x).sqrt())
  return f(u)/(E+k*u)
 return 2*sum(regular(x) for x in bins[n])*step/k
bins={}
def test(r,n,den=1000):
 bins[n]=[A(j).union(j+1)/n for j in range(n)]
 a=A(1)/den
 H=A(10)**6
 grid=[a*(H/a)**(A(i)/r) for i in range(r+1)]
 grid=sorted(grid+[A(3)/2,A(8)/3])
 Y=[excess(x) for x in grid]
 ctx.prec=112
 data=[]
 for p in [A(0),A(3)/4,A(4)/3]:
  # Under k<.001 use bound on entire paired angular integral/k.
  lo=a*100*L*(2+L*a*a)
  hi=8*W*W/H**2
  out=A(0,'1')*(lo+hi)
  for x,y,u,v in zip(grid,grid[1:],Y,Y[1:]):
   assert 0<u<v
   k=x.union(y)
   z=u.union(v)
   val=angular(k,p,n)
   assert val.is_finite()
   out+=val*(y-x)*z*(2+z)/(k*k)
  out*=8*alpha**2
  data.append(out)
  pr('mesh %d x %d, p, m^2 difference x 10^7, low and high tail bounds x 10^7'%(r,n),p,out.lower()*10**7,out.upper()*10**7,lo*8*alpha**2*10**7,hi*8*alpha**2*10**7)
 ctx.prec=1024
 return data
if __name__=='__main__':
 print(ctx.prec)
 pr('moment bound and total',L,W)
 coarse=test(500,32)
 medium=test(3000,128)
 fine=test(6000,128,100000)
 for res in [medium,fine]:
  assert all(res[0]>x for x in res[1:])
  assert all(x.overlaps(y) for x,y in zip(res,fine))
 assert all(x.overlaps(y) for x,y in zip(coarse,fine))
 assert fine[0].overlaps(A("3.924e-7","4.4e-9"))
