import csv
from fractions import Fraction as F
from math import isqrt
from collections import defaultdict
S=2**100
def lens(d,n,a,b,c):
 assert 0<=c<=min(a,b)
 if not c:return None
 if c==min(a,b):return (F(0),F(0))
 if d==2:
  u=F((a-c)*(b-c),n*c)
  return u,u
 A=isqrt(a*S*S//n);B=isqrt(b*S*S//n)
 def bound(t):
  L=A+t;M=B+t
  u=0;v=min(L,M)
  while v-u>1:
   p=(u+v)//2
   if n*p*p*(3*L*M-2*p*(L+M)+p*p)<c*S*S*(L*M-p*p):u=p
   else:v=p
  p=u if t else v
  return F((L-p)*(M-p),p*S)
 a,b=bound(0),bound(1)
 assert 0<=a<=b<=a+F(1,10**24)
 return a,b
def estimates(row):
 d,_,_,n,H,t1,t2,*r=row
 def both(a,b):return (F(a,b)**2,)*2 if b else None
 yield ('chain',both(t1,H),both(t2,H))
 w=[];z=[]
 for i in (0,8):
  A=lens(d,n,*r[i:i+3]);B=lens(d,n,*r[i+3:i+6])
  w.append(tuple((a+b)/2 for a,b in zip(A,B)) if A and B else None)
  z.append(both(r[i+6],H*r[i+7]))
 yield ('lens',*w)
 yield ('RW',*z)
def score(bounds,target):
 if not bounds:return (0,0,0)
 a,b=bounds
 assert (F(9,16)*target<=a)==(F(9,16)*target<=b)
 assert (a<=F(25,16)*target)==(b<=F(25,16)*target)
 return int(F(9,16)*target<=a<=F(25,16)*target),1,int(a>target)
def scrambled_labels_check():
 # Exact adversarial count ratios from uniform null squares
 assert lens(2,100,30,18,12)==(F(9,100),)*2
 assert lens(4,100,0,1,0)==None
 assert lens(4,100,1,2,1)==(0,0)
scrambled_labels_check()
stats=defaultdict(list)
with open('cases.csv') as f:
 rows=csv.reader(f);next(rows)
 for line in rows:
  row=list(map(int,line))
  for label,a,b in estimates(row):
   targets=[F(49,400),F(9,25)] if label=='chain' else [F(9,100),F(15,100)]
   stats[row[0],row[1],label].append((score(a,targets[0]),score(b,targets[1])))
print('d mean method | within25,returned,overestimate | per-target hits | paired hits/48')
for key,items in stats.items():
 assert len(items)==48
 counts=[sum(k[j] for pair in items for k in pair) for j in range(3)]
 print(*key,'|',*counts,'|',*[sum(pair[i][0] for pair in items) for i in (0,1)],'|',sum(a[0]*b[0] for a,b in items))
for d in (2,4):
 for n in (512,2048):
  outcomes=[[a[0]*b[0] for a,b in stats[d,n,s]] for s in ('chain','lens')]
  print('all four pass',d,n,sum(a*b for a,b in zip(*outcomes)),'/ 48')
