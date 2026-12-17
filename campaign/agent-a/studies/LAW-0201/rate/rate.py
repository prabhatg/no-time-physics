from flint import arb as A,acb as C,ctx
import csv
ctx.prec=125
def ticks(x):
 def lo(a):return int((a*10**8).lower().floor().unique_fmpz())
 return lo(x),-lo(-x)
D={int(w):(A(int(l)+int(h))+A(0,int(h)-int(l)))/(2*10**10) for w,l,h in csv.reader(open('D.csv'))}
rows=[r for f in ['neutral.csv','localized.csv'] for r in csv.DictReader(open(f))]
for mass in ['1.50','1.99']:
 m=A(mass)
 S={int(r['W']):(A(int(r['Slo'])+int(r['Shi']))+A(0,int(r['Shi'])-int(r['Slo'])))/(2*10**7) for r in rows if int(r['L'])==16*int(r['W']) and r['m']==mass}
 for w in [16,32,48]:
  q=2*w if w<48 else 64
  p=((S[w]-1)/(S[q]-1)).log()/(A(q)/w).log()
  x=(q*q*S[q]-w*w*S[w])/(q*q-w*w)
  print(mass,w,q,'order',*ticks(p),'Richardson',*ticks(x))
  if w!=48:assert abs((S[w]-1)/(S[q]-1)/4-1)<A('.10')
 E=(m*m+4).sqrt();gap=A(8).sqrt()-E
 derivative=C.integral(lambda t,_: t*(1-t)/(1-t*(1-t)*m*m),0,1).real/(16*A.pi()**2)
 for w,u in D.items():
  prefactor=2*u/(E*gap*derivative)
  print(mass,w,'predicted',*ticks(prefactor),end=' ')
  if w in S:
   ratio=(S[w]-1)*w*w/prefactor
   print('observed',*ticks((S[w]-1)*w*w),'obs/pred',*ticks(ratio))
  else:print('holdout')
