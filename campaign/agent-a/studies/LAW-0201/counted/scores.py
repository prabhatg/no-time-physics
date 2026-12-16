from flint import arb as A,ctx
import sys
ctx.prec=100
r={}
for row in open(sys.argv[1]):
 m,z,shift,mode,h,t,flag,x,y=map(int,row.split())
 r[m,z,shift,t,mode,h,flag]=(A(x+y)+A(0,y-x))/(2*10**6)
def ticks(x):
 def lo(x):return int((x*10**6).lower().floor().unique_fmpz())
 return [lo(x),-lo(-x)]
print('m,z,shift,t,Alo,Ahi,Blo,Bhi,ratioLo,ratioHi,invGaLo,invGaHi,invGbLo,invGbHi,pass')
for m,z,shift,t in sorted(set(k[:4] for k in r)):
 def change(mode):
  return r[m,z,shift,t,mode,2,mode]-r[m,z,shift,t,mode,1,mode]
 h=(1+1/A(m)).log()/2
 area=A(m*(m+1))/t
 a=change(0)/(4*area*h*h)
 b=change(1)/(8*area*h)
 assert a>0 and (abs(b/a+1)<A('.01') or abs(b/a+1)>A('.01'))
 print(m,z,shift,t,*(j for x in [a,b,b/a,a*4*A.pi(),-b*4*A.pi()] for j in ticks(x)),int(abs(b/a+1)<A('.01')),sep=',')
