from flint import arb as A,ctx
import csv
ctx.prec=128
def box(x,y):return (A(x+y)+A(0,y-x))/(2*10**10)
def show(x):
 if not x.is_finite():return ("NA","NA")
 def lo(a):return int((a*10**6).lower().floor().unique_fmpz())
 return lo(x),-lo(-x)
prior={}
print('W,b,speedLo,speedHi,gridLo,gridHi,invLo,invHi,FLo,FHi,slopeLo,slopeHi,passIR,passGrid')
for r in csv.reader(open('sums.csv')):
 W,b,*n=map(int,r)
 k,h,c,v=map(box,n[::2],n[1::2])
 inv=k/(k-h)
 F=24*A.pi()**2*(k-h)
 slope=A(2).log()/(inv-prior[b]) if b in prior else A("nan")
 prior[b]=inv
 print(W,b,*(z for x in [c,v,inv,F,slope] for z in show(x)),int(abs(c-1)<A('.01')),int(v<A('1.01')*c),sep=',')
