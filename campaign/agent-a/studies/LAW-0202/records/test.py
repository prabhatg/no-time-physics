import sys
from flint import arb as A,ctx
from csv import DictReader
ctx.prec=125
def ball(l,h):return (A(l+h)+A(0,h-l))/(2*10**9)
def low(x):return int((x*10**9).lower().floor().unique_fmpz())
def high(x):return -low(-x)
lines=list(DictReader(open('../fermion/boost.csv')))
masks=[list(map(int,r.split())) for r in open('../order/masks.log').readlines()[1:9]]
def energy(P,name,m):
 if name=="both" and len(sys.argv)>1:
  row,=[r for r in DictReader(open("../closure/mass.csv")) if [int(r[k]) for k in ("k","n","P","m")]==[128,10,P,m] and r["mode"]=="two"]
  return ball(int(row["ELo"]),int(row["EHi"]))
 row,=[r for r in lines if [int(r[k]) for k in ('k','n','N','P','R','m')]==[128,10,26,P,2,m] and r['mode']==name]
 return ball(int(row['poleLow']),int(row['poleHigh']))
def T(P):
 a=A(1)/128
 y=A(P)*a/2
 d=a.tanh()**2
 b=1-y.cos()
 return 2*((((1-d)*(1+y.sin()**2)+d*b**2).sqrt()-d*b)/(1-d)).acosh()/a
print("P m100 d n M labLo labHi bothLo bothHi bestContrastLo phaseErrorHi trials driftTrials".replace("both","closure" if len(sys.argv)>1 else "both"))
for P in [1,2,3]:
 for m in [150,199]:
  f,g=[(T(P)-energy(P,r,m))*100/(200-m) for r in ['lab','both']]
  assert f>0 and g>0
  for d,n,s,*_ in masks:
   M=4*max(i for i in range(s+1) if i**d<=s)
   e=A('.01')
   c=abs((A.pi()*M*(f-g)).sin())
   # Lipschitz price for worst of the two clocks and analyzer rounding
   prec=(A.pi()*M*(f+g)).rad()+A('1e-6')
   def certified(err):
    delta=2*A.pi()*max(f,g)*err+prec
    if M==0 or c<delta:return -1
    assert c>delta
    return int((8*A(20).log()/(c-delta)**2).upper().ceil().unique_fmpz())
   print(P,m,d,n,M,low(f),high(f),low(g),high(g),low(c),high(2*A.pi()*max(f,g)*e+prec),certified(e),certified(M*e))
