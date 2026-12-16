from hierarchy import *
from cuts import calc
# Fixed endpoints from hierarchy scan bound only the root of the charge equation.
for key,groups,ml,mh in [('eight',[(8,9)],'2.14323387530e-24','2.14323387534e-24'),('family',family,'1.12710281660e-70','1.12710281666e-70')]:
 ml,mh=A(ml),A(mh)
 assert optimize(ml,groups)[1]>target>optimize(mh,groups)[1]
 # At fixed multiplier light cost ∫_0^(12r/g) (x/(x+a))^(3/2) dx/6 decreases with mass.
 gl=optimize(mh,groups)[0];gh=optimize(ml,groups)[0]
 g=gl.union(gh)
 a=4*ml.union(mh)**2
 ctx.prec=160
 us=[top(i,g) for i in range(5)]
 def part(k,kind):
  Q=k*k
  if kind=='z':fun=lambda t,T,J:J/(t+Q)
  if kind=='p':fun=lambda t,T,J:T*12*Q*Q/(B*(t+Q)*(t+4*Q))
  if kind=='drop':fun=lambda t,T,J:T*Q/(B*(t+Q))
  val=calc(us,fun)
  for n,v in groups:
   r=A(v)/9
   U=a+12*r/g
   if kind=='p':m=4*Q/B*(4*(U+Q)/(U+4*Q)).log()/6
   if kind=='drop':m=Q*(1+U/Q).log()/(6*B)
   if kind=='z':m=2*r*(1+U/Q).log()
   err=fun(A(0),A(1)/6,2*r)*a*(1+2*(U/a).log())
   val+=n*(m+A(0,err))
  return val
 for k in [A('.25'),A('.5')]:
  pr(key+' k,p,X,z',k,part(k,'p'),1-part(k,'drop'),part(k,'z'))
 for j,goal in [('p',A('.05')),('drop',A('.01'))]:
  lo=A('0.001');hi=A('.5')
  for _ in range(45):
   mid=(lo+hi)/2
   if part(mid,j)<goal:lo=mid
   else:assert part(mid,j)>goal;hi=mid
  assert part(lo,j)<goal<part(hi,j)
  pr(key+' '+j+' k/MP',lo.union(hi)/MP)
 ctx.prec=1900
