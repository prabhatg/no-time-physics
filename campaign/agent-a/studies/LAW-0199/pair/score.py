from flint import arb as A,ctx
import csv,sys
ctx.prec=144
def ball(lo,hi):return (A(lo+hi)/2+A(0,(hi-lo)/2))/10**10
def down(x):return int((x*10**7).lower().floor().unique_fmpz())
def ticks(x):return [down(x),-down(-x)]
data={}
print('L,W,g,P,common,klLo,klHi,Slo,Shi,driveLo,driveHi,normLo')
for row in csv.reader(open('fine.csv' if 'fine' in sys.argv else 'width.csv' if len(sys.argv)>1 else 'levels.csv')):
 L=int(row[0].split("w")[0]);W,g,p,h,a,b,c,d,v=map(int,row[1:])
 T,E=ball(a,b),ball(c,d)
 k=row[0],W,g,h
 if not p:
  data[k]=E
  continue
 E0=data[k]
 kl=L*2*A.pi()/W*(1-E0**2/4).sqrt()
 S=(T-E)/(A(4+p*p).sqrt()-(E0**2+p*p).sqrt())
 R=(T-E)/(2-E0)
 Z=1/(1+A(v)/10**5) if h else A(0)
 print(row[0],W,g,p,h,*ticks(kl),*ticks(S),*ticks(R),down(Z),sep=',')
