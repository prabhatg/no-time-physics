"""Feed all certified pair beats to every order without changing the events."""
import csv,itertools
from fractions import Fraction as F
def count(a,x,d):
 y=a*32**d*x**d
 l,r=0,10000
 while r-l>1:
  m=(l+r)//2
  if m**d<=y:l=m
  else:r=m
 assert l**d<=y<r**d
 return l
def gate(x,y):return x>0 and y>0 and 2*(9*y)**2<=(10*x)**2<=2*(11*y)**2
for r in list(open('records/results.log'))[1:]:
 p,m,d,n,cycles,l,h,u,v,*_=map(int,r.split())
 if p!=2:continue
 a,b,c=next(tuple(map(int,x.split()[2:5])) for x in open('order/ruler.log') if list(map(int,x.split()[:2]))==[d,n])
 for mode,low,high in [('lab',l,h),('both',u,v)]:
  x,y,z=[count(t,F(1),d) for t in [a,b,c]]
  out=[]
  for t in range(count(a,F(low,10**9),d),count(a,F(high,10**9),d)+1):
   j,k,r=gate(x,t),gate(t,z),y>0 and 9*y<=10*t<=11*y
   out.append((j,k,r,j and k and r))
  assert len(set(out))==1
  print(d,n,mode,m,*map(int,out[0]))
