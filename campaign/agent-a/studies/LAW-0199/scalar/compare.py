"""Interval propagation and matched periodic calibration."""
from flint import arb as A,ctx
ctx.prec=156
def interval(v):return A(int(v),20)/10**8
def ticks(x):
 a=int((x*10**5).lower().floor().unique_fmpz())
 b=int((x*10**5).upper().ceil().unique_fmpz())
 return str(a)+'..'+str(b)
def out(*items):print(*(ticks(x) if type(x)==A else x for x in items))
data={}
for row in open('poles.log'):
 model,ab,seam,k,dim,E=row.split()
 data[model,int(ab),int(seam),int(k)]=interval(E)
def hullmin(values):
 return A(min(x.lower() for x in values)).union(A(min(x.upper() for x in values)))
def rival(C,B,y):
 n=len(C);pi=A.pi()
 def energy(k):
  return sum(v*(1+sum(2*(((k-j)*pi*2*d)/n).cos() for d in range(1,n//2))+((k-j)*pi).cos())/n for j,v in enumerate(C))
 rest=sum(1/(B+2*(x-C[0])) for x in C)
 levels=[energy(i+A(y)/2)+energy(2-i-A(y)/2) for i in range(n)]
 T=hullmin(levels)
 def f(z):return sum(1/(v-T+z) for v in levels)-rest
 lo=A('.0001');hi=A(2)
 assert f(lo)>0>f(hi)
 # uncertainty propagates separately through two monotone bisections
 l=lo;r=hi
 for i in range(50):
  x=(l+r)/2
  if f(x)>0:l=x
  else:r=x
 L=l
 l=lo;r=hi
 for i in range(50):
  x=(l+r)/2
  if f(x)<0:r=x
  else:l=x
 return L.union(r),T
for model in ['spin','bare','sea']:
 n=8 if model=='spin' else 4
 d=A(256899702)/10**8 if model=='spin' else A(0)
 def energy(Q,s,k):
  if model=='spin' and not Q:s=0
  k=min(k%n,(-k-s*Q)%n)
  return data[model,Q,s,k]+Q*d
 def line(s):
  V=energy(0,s,0)
  return [energy(1,s,k)-V for k in range(n)]
 C=line(0);M=C[0];E=energy(2,0,0)-energy(0,0,0);B=2*M-E
 assert abs(M-1)<A('.0001') and B>0
 if model!='spin':assert abs(C[1]-A(2).sqrt())<A('.0001') and abs(B-A(1)/8)<A('.0001')
 K=(4*M*M+4).sqrt()-(E*E+4).sqrt()
 out(model,'periodic M C1 C2 E0 B0 K',M,C[1],C[2],E,B,K)
 for s in range(2):
  V=energy(0,s,0);A1=line(s)
  levels=[x+A1[(2-s-i)%n] for i,x in enumerate(A1)]
  T=hullmin(levels)
  if model!='bare':
   for k in range(1,n):
    D=energy(0,s,k)-V
    assert D>0 and D+2*hullmin(A1)>T
  index=(2-s)
  Y=energy(2,s,index)-V
  X=T-Y
  assert X>0
  YR,TR=rival(C,B,s)
  if s==0:assert TR.overlaps(T)
  out('seam',s,'V T E2 B2 ratio S',V,T,Y,X,X/B,X/K)
  out('splits',*levels)
  if not s:P=X
  else:out('twisted/periodic',X/P)
  out('matched contact T B2 S relative-error',TR,YR,YR/K,YR/X-1)
  if model=='spin':
   assert X>B
   if s==0:assert X/B>A('1.026') and X/B<A('1.027') and YR/X>A('1.20')
   else:assert X/P>A('1.53')
  else:
   assert T<A('2.84')
   if model=='bare':assert abs(YR/X-1)<A('.001')
   else:
    assert YR/X>A('1.15')
    if s==0:
     assert X/B<A('2.27') and C[0]+C[2]<2*C[1]
     out('forced balanced B2 ratio',2*C[1]-Y,(2*C[1]-Y)/B)
    else:assert X/P>A('1.14')
