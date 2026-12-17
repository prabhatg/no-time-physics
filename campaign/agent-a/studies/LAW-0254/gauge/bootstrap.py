from flint import arb as R,ctx
def series(y,p,n):
 Y,P=[y],[p]
 A,B,C=[],[],[]
 for j in range(n):
  def mul(a,b):return sum(x*z for x,z in zip(a,b[::-1]))
  A.append(mul(Y,Y));B.append(mul(Y,A));C.append((1 if not j else 0)-mul(A,A))
  Y.append(P[-1]/(j+1));P.append(mul(B,C)/(4*(j+1)))
 return Y,P
def step(y,p,h):
 box=[y+R(0,'.01'),p+R(0,'.02')]
 w,v=series(*box,1)
 assert box[0].contains_interior(y+R(0,h)*w[1])
 assert box[1].contains_interior(p+R(0,h)*v[1])
 def shift(a,b):
  q=b[-1]
  for k in a[::-1]:q=q*h+k
  return q
 return (*[shift(a,b) for a,b in zip(series(y,p,15),series(*box,16))],*box)
def test(bits):
 ctx.prec=bits
 h=R('.01')
 y=R('.2');p=(1-(1-y**4)**2).sqrt()/4
 D=R(16)*R('1e-6')*(R('.15')**2+R('.4')**2+R('.2')**2).sqrt()
 w=R('.2');E=R('3.381e-11')
 maxrate=R(0);peak=R(0)
 for i in range(2000):
  W=R('.2' if i<850 else '.5' if i<1100 or i>=1450 else '1.5')
  if W>w:D*=W/w
  w=W
  y,p,Y,P=step(y,p,h)
  Dstar=(D*R('1.1')+R('1e-10')).upper()
  V=Y+R(0,Dstar/w)
  if i<1050:assert V<1
  if 1050<=i<1200:assert P>Dstar
  if 1200<=i<1370:assert V>1
  if 1370<=i<1400:assert P< -Dstar
  if i==1399:assert y+Dstar/w<1
  slope=(3*V**2-7*V**6)/4
  L=abs(slope+w*w).upper()/(2*w)
  rate=abs(V).upper()**3*(abs(P).upper()+Dstar)
  E=(E*(h*rate).exp()).upper()
  D=((D+h*8*abs(V).upper()**3*E)*(L*h).exp()).upper()
  assert D<Dstar,(i,D,Dstar,L,rate)
  maxrate=max(rate,maxrate);peak=max(peak,D/w)
  if i+1 in [1100,1180,1200,1250,1300,1370,1400,1450,1500,1650,1750,2000]:
   print(bits,i+1,y.str(8),p.str(8),(D/w).str(8),E.str(8))
 assert E<R("1.36e-10")
 print('max',peak.str(9),maxrate.str(9))
for b in [128,192]:test(b)
