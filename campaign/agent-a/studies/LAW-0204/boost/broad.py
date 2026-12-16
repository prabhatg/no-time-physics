import strip as s
from strip import r,tiny,test,real
def tick(x):
 a=int(float(real(x))*10**8)
 assert abs(real(x)*10**8-a)<1
 return a
def at(x,y):
 def profile(ell,Q):
  return 1+(x if Q<2*s.spacing**2 else y)
 s.factor=profile
 return test(P)[2]
s.static=True
s.length=1
for inv in [1,2]:
 s.spacing=r(1)/inv
 for P in range(4):
  c=at(0,0)
  u=at(1,0)
  v=at(0,1)
  a=(at(2,0)-2*u+c)/2
  b=(at(0,2)-2*v+c)/2
  t=at(1,1)-u-v+c
  d=u-a-c
  e=v-b-c
  coeff=[c,d,e,a,t,b]
  tiny(at(3,5)-(c+3*d+5*e+9*a+15*t+25*b))
  print(inv,P,'polynomial',*map(tick,coeff))
  if not P:base=coeff
  else:
   print(inv,P,'delta',*map(tick,[x-y for x,y in zip(coeff,base)]))
   tiny(t)
   if inv==1:
    tiny(e)
    tiny(b)
   else:
    assert real(e-base[2])<0 and real(b-base[5])<0
   assert real(a)>0
   def Q(P):
    h=s.spacing
    z=r(P)/2
    delta=(1+h*h+z*z).sqrt()-(1+z*z).sqrt()
    return h*h-delta*delta
   ratio=Q(P)/Q(0)
   assert ratio>1
   for R in [r(1),ratio]:
    low=c+(R-1)*d+(R-1)*(R-1)*a-base[0]
    mid=R*d+2*R*(R-1)*a-base[1]
    top=R*R*a-base[3]
    print(inv,P,'bound',*map(tick,[R,low,mid,top]))
    assert all(real(v)<0 for v in [low,mid,top])
