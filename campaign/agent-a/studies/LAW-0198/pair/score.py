import csv
from flint import arb as A,ctx
ctx.prec=160
def lo(v):return int((v*10**8).lower().floor().unique_fmpz())
def ticks(v):return (lo(v),-lo(-v))
def ball(x,y):return (A(x+y)/2+A(0,(y-x)/2))/10**10
data={}
for row in csv.reader(open('cert.csv')):
 L,W,b,m,g,p,st,lam=row[:8]
 t=list(map(int,row[8:]))
 T,U,E=[ball(x,y) for x,y in zip(t[::2],t[1::2])]
 assert E<T
 key=(int(L),int(W),int(b),m,g,st,lam)
 assert int(p) not in data.setdefault(key,{})
 data[key][int(p)]=(T,U,E)
print('L,W,wire,model,g,mode,lambda,P,klLo,klHi,Slo,Shi,TerrLo,TerrHi,EerrLo,EerrHi,driveLo,driveHi')
s={}
for key,vals in data.items():
 L,W,b,m,g,st,l=key
 T,U,E=vals[0];assert T.contains(2)
 kl=(1-E*E/4).sqrt()*L*2*A.pi()/W
 for p,(t,u,e) in sorted(vals.items()):
  if not p:continue
  tc=A(4+p*p).sqrt();ec=(E*E+p*p).sqrt()
  score=(t-e)/(tc-ec)
  print(*key,p,*ticks(kl),*ticks(score),*ticks(t-tc),*ticks(e-ec),*ticks((t-e)/(2-E)),sep=',')
  if m=='line' and g=='1.0':s[L,W,b,st,l,p]=score
for L,W in [(384,8),(512,8),(768,8),(576,12),(768,16)]:
 def read(b,st='avg',l='1.0',p=2):return s[L,W,b,st,l,p]
 assert read(0)>A('1.13') and abs(read(2)-1)<A('.012')
 assert read(2,'ret')>A('1.03')
 if W==8:assert read(0,'ret')>read(0)
 if L==384:
  for mode,x,y in [('avg','1.052','1.054'),('ret','1.063','1.065')]:
   assert read(0,mode,x)>1>read(0,mode,y)
  assert all(abs(read(0,'avg','1.053',p)-1)<A('.01') for p in [1,2])
  assert read(0,'avg','1.053',3)>A('1.06')
 if W==12:assert all(abs(read(2,p=p)-1)<A('.01') for p in [1,2,3])
 if W==16:assert read(2,p=3)>A('1.01')
