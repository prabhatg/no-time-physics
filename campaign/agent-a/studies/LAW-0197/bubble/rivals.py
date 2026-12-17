"""Use the invariant primitive to test what a change in calibration buys."""
from flint import arb as A,ctx
ctx.prec=144
def primitive(s,t):
 if s>0:return ((s/(4-s)).sqrt()*t).atan()/(s*(4-s)).sqrt()
 if s<0:return ((-s/(4-s)).sqrt()*t).atanh()/(-s*(4-s)).sqrt()
 return t/4
def interval(f,l,h,target):
 # dyadic endpoints. Strict test on both sides independently.
 assert f(l)<target<f(h)
 for i in range(55):
  m=(l+h)/2
  x=f(m)
  assert x<target or x>target
  if x<target:l=m
  else:h=m
 assert f(l)<target<f(h)
 return int((l*10**9).floor().unique_fmpz()),int((h*10**9).ceil().unique_fmpz())
def tmax(p):
 return 8/((1+(A(p)/2+4)**2).sqrt()+(1+(A(p)/2-4)**2).sqrt())
rows={}
for row in open('scores.log'):
 if row.startswith('slope'):continue
 L,p,b,c,*data=row.split()
 if L=='0' and b=='0': rows[c,int(p)]=[A(x)/10**9 for x in data[2:4]]
for c,p0 in sorted(rows):
 if p0!=2:continue
 m=2*(1-(A(int(c[1:]))/1000)**2).sqrt() if c[0]=='k' else A(c)
 z=m/2
 # B at rest after q=tan θ and t=tan(θ/2).
 y=(2*((1+z)/(1-z)).sqrt().atan()/(1-z*z).sqrt()-A.pi()/2)/(8*z)
 same=interval(lambda s:primitive(s,A(1)),A(-4),A(4)-A('1e-6'),y)
 assert same[1]<0 if c=='1' else 0<same[0] and same[1]<m*m*10**9
 print(c,'fixed-coupling s',*same)
 cut=primitive(m*m,tmax(0))
 for p in [2,4]:
  T=A(4+p*p).sqrt()
  K=T-(m*m+p*p).sqrt()
  G=lambda s:primitive((T-K*s)**2-p*p,tmax(p))
  lo,hi=interval(lambda s:-G(s),A('1e-8'),A(1),-cut)
  assert hi<10**9
  x,Y=rows[c,p]
  if p==2:
   delta=K*(x-1)
   assert delta>0
  else:
   assert x+2*delta/K>x
   if c=='1':assert T-K*x<p
  print(c,'P',p,'cut score',lo,hi,'collective floor',int(((A(1) if p==2 else x+2*delta/K)*10**9).floor().unique_fmpz()))
