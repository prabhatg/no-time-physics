"""Feed all certified pair beats to every order without changing the events."""
import csv,itertools
from fractions import Fraction as F
data={}
for L,W,wire,model,g,p,st,lam,*t in csv.reader(open('pair/cert.csv')):
 data[L,W,wire,model,g,st,lam,int(p)]=list(map(int,t))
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
for key,t in data.items():
 L,W,wire,model,g,st,lam,p=key
 if p:continue
 s=data[L,W,wire,model,g,st,lam,2]
 for i in ([4] if st=="ret" else [2,4]):
  lo=F(s[0]-s[i+1],t[1]-t[i])
  hi=F(s[1]-s[i],t[0]-t[i+1])
  bits=[]
  for row in open('order/ruler.log'):
   d,n,A,B,C=map(int,row.split()[:5])
   a,b,c=[count(z,F(1),d) for z in (A,B,C)]
   flags=[]
   for u in range(count(A,lo,d),count(A,hi,d)+1):
    j,k,l=gate(a,u),gate(u,c),b>0 and 9*b<=10*u<=11*b
    flags.append((j,k,l,j and k and l))
   assert len(set(flags))==1
   bits.append(flags[0])
  print(L,W,wire,model,g,st,lam,i//2-1,*map(sum,zip(*bits)))
