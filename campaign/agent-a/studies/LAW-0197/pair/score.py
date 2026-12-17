import csv
from flint import arb as A,ctx
ctx.prec=160
table={}
def lo(t):return int((t.lower()*10**8).floor().unique_fmpz())
def hi(t):return -lo(-t)
def ball(x,y):
 return (A(x+y)/2+A(0,(y-x)/2))/10**10
def ticks(v):
 return [lo(v),hi(v)]
for row in csv.reader(open('cert.csv')):
 L,name,g,P=row[:4]
 t=list(map(int,row[4:]))
 T,e,b=[ball(x,y) for x,y in zip(t[::2],t[1::2])]
 assert e<T and b<e
 table[int(L),name,g,int(P)]=(T,e,b)
assert len(table)==30
print('L,scheme,g,back,kLo,kHi,klLo,klHi,S2lo,S2hi,S4lo,S4hi,translation4lo,translation4hi,deltaLo,deltaHi,linearLo,linearHi,inverseLo,inverseHi')
fits={}
for L,name,g,P in table:
 if P:continue
 a=[table[L,name,g,p] for p in (0,2,4)]
 for n in [1,2]:
  E=a[0][n];kap=(1-E*E/4).sqrt();kl=kap*A.pi()*L/4
  b,d=[r[0]-r[n] for r in a[1:]]
  x,y=[(A(4+p*p)).sqrt()-(E*E+p*p).sqrt() for p in [2,4]]
  shift=b-x
  s=b/x;z=d/y;u=(d+2*shift)/y
  assert s>A('1.1') and u>z>1
  linear=(s-1)/kap;inv=(s-1)*kl
  if L==384:fits.setdefault((name,n),[]).append((kap,kl,linear,inv))
  if n==1:first=s
  else:assert abs(s-first)<A('.001')
  print(L,name,g,n-1,*ticks(kap),*ticks(kl),*ticks(s),*ticks(z),*ticks(u),*ticks(shift),*ticks(linear),*ticks(inv),sep=',')
for key,r in fits.items():
 assert len(r)==3 and r[2][0]/r[0][0]>3
 for j in [2,3]:
  assert not r[1][j].overlaps(r[2][j])
  # Even +/- one full score point in percent cannot reconcile localized rows.
  vals=[]
  for kap,kl,h,c in r[1:]:
   vals.append(h+A(0,(A(".01")/kap).upper()) if j==2 else c+A(0,(A(".01")*kl).upper()))
  assert not vals[0].overlaps(vals[1])
 assert min(x[1] for x in r[1:])>10
