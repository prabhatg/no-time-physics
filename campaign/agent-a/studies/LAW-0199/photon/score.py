import csv
from flint import arb as A,ctx
ctx.prec=160
def lo(x):return int((x*10**7).lower().floor().unique_fmpz())
def ticks(*xs):return [v for x in xs for v in [lo(x),-lo(-x)]]
def ball(a,b):return (A(a+b)/2+A(0,(b-a)/2))/10**10
vals={};scores={};res={}
for file in ['prior.csv','cert.csv']:
 for r in csv.reader(open(file)):
  L,W,b,m,g,p,st,l=r[:8]
  assert m=='line' and l=='1.0' and int(L)==48*int(W)
  key=int(W),int(b),int(float(g)),st
  assert int(p) not in vals.setdefault(key,{})
  vals[key][int(p)]=ball(*map(int,r[8:10])),ball(*map(int,r[-2:]))
print('W,mode,g,type,P,Slo,Shi,driveLo,driveHi,klLo,klHi,excessLo,excessHi,pass')
for key,row in sorted(vals.items()):
 W,b,g,st=key
 t0,e0=row[0]
 assert t0.contains(2)
 kl=96*A.pi()*(1-e0**2/4).sqrt()
 assert kl>10
 for p,(t,e) in sorted(row.items()):
  if p==0:continue
  y=A(4+p*p).sqrt()-(p*p+e0**2).sqrt()
  s=(t-e)/y;ex=t-e-y
  assert abs(1-s)<A('.01') or abs(1-s)>A('.01')
  print(*key,p,*ticks(s,(t-e)/(2-e0),kl,ex),int(abs(1-s)<A('.01')),sep=',')
  res[W,b,g,st,p]=ex
  scores[W,b,g,st,p]=s
with open('shell.csv','w') as f:
 print('W,order,totalLo,totalHi,softLo,softHi,middleLo,middleHi,edgeLo,edgeHi',file=f)
 for W in (8,12,16):
  for order,seq in [('up',[0,3,4,2]),('down',[0,5,6,2])]:
   a=[res[W,i,1,'avg',2] for i in seq]
   delta=a[0]-a[-1];assert delta>0
   terms=[(v-u)/delta for v,u in zip(a,a[1:])]
   if order=='down':terms.reverse()
   assert sum(terms).contains(1)
   print(W,order,*ticks(delta,*terms),sep=',',file=f)
with open('intercepts.csv','w') as f:
 print('mode,g,type,P,quadLo,quadHi,linLo,linHi',file=f)
 for W,b,g,st,p in sorted(scores):
  if W!=8 or b==201:continue
  y=[scores[w,b,g,st,p] for w in (8,12,16)]
  x=[A(1)/w**2 for w in (8,12,16)]
  def fit(ids):
   r=0
   for i in ids:
    t=y[i]
    for j in ids:
     if j!=i:t=t*x[j]/(x[j]-x[i])
    r+=t
   return r
  print(b,g,st,p,*ticks(fit([0,1,2]),fit([1,2])),sep=',',file=f)
