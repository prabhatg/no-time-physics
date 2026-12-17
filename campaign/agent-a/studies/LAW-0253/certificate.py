"""Validated monodromy for the conservative microscopic oscillator. No cosmological averaging here."""
from flint import arb as R,ctx
def series(y,n,k):
 # y,p followed by (mode, derivative) x 2 basis vectors x (scalar,+,-)
 tab=[[u] for u in y]
 Y,P=tab[:2]
 a,b,c,d,f,g=[],[],[],[],[],[]
 for j in range(n):
  def mul(l,r):
   return sum(p*q for p,q in zip(l,reversed(r)))
  a.append(mul(Y,Y));b.append(mul(a,Y));c.append(mul(b,b));d.append(k*mul(b,P))
  f.append((7*c[j]-3*a[j])/4)
  g.append(1-a[j]*0-mul(a,a) if j==0 else -mul(a,a))
  deriv=[P[j],mul(b,g)/4]
  for i in range(2,14,2):
   deriv.extend([tab[i+1][j],-k*k*tab[i][j]-(mul(f,tab[i]) if i<6 else (1 if i<10 else -1)*mul(d,tab[i]))])
  for t,w in zip(tab,deriv):t.append(w/(j+1))
 return tab
def run(bits,N,L):
 ctx.prec=bits
 a=R(1);s=R(0)
 for j in range(bits):
  s+=a
  a*=R((8*j+3)*(8*j+7))/(128*(j+1)**2)
 period=2*R.pi()*(s+R(0,R(2)**(1-bits)))
 k=R(2)/5
 y=[R(1),R(2).sqrt()/8]+[R(1),R(0),R(0),R(1)]*3
 h=period/L
 for step in range(L):
  # Picard tube for [0,h] via interval inclusion. Strict box for each state.
  T=R(0,h.abs_upper())
  box=[y[0]+R(0,"0.02"),y[1]+R(0,"0.05")]+[y[i]+R(0,(y[i].abs_upper()+y[i^1].abs_upper()+1)/5) for i in range(2,14)]
  grad=series(box,1,k)
  assert all(w.contains_interior(v+T*p[1]) for w,v,p in zip(box,y,grad)),step
  rem=series(box,N,k)
  poly=series(y,N-1,k)
  for i,t in enumerate(poly):
   value=rem[i][N]
   for c in t[::-1]:value=value*h+c
   y[i]=value
 assert y[0].contains(1) and y[1].contains(R(2).sqrt()/8)
 print(bits,N,L,period.str(16))
 for i in [2,6,10]:
  a,b,c,d=y[i:i+4]
  tr=a+d;det=a*d-b*c
  assert det.contains(1) and abs(tr)>2
  mu=(abs(tr)/2).acosh()/period
  print('map',i,*(x.str(13) for x in [a,b,c,d,tr,det,mu]))
  assert mu>R('.1199') if i==2 else mu>R('.03194')
run(160,28,320)
run(224,32,400)
