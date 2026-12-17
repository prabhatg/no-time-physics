import csv
from collections import Counter
from inputs import read
from screen import net,powerset,offsets
from itertools import product
r={x[0]:x for x in read()}
def sets(Q,L,t):
 ans=[]
 Q=tuple(map(tuple,Q))
 for q,s in zip(offsets(Q),powerset(range(len(Q[0])))):
  d=tuple(sum(x[int(j)-1] for j in t)-a for x,a in zip(L,q))
  if any(1-sum(x)<=a<0 for a,x in zip(d,Q)):continue
  B=tuple(i for i,a in enumerate(d) if a<0)
  if sum(sum(Q[i])-1 for i in B)-len(s)==1:ans.append((s,B))
 return ans
def test():
 t=[x for x in csv.DictReader(open("rows.csv")) if x['source']=='SM' and x['max']=='1' and x['gate']=='pass' and x['bareD']!='0' and x['TFF']=='0']
 counts=Counter()
 for x in t:
  i,code,source,Q,L,T,F,H,S,O=r[x['row']]
  if len(H)!=1:continue
  for j,k,h in sorted(set(product(T,F,H))):
   if any(net(j+k+h)):continue
   options=[sets(Q,L,w) for w in (j,k,h)]
   kind='lower'
   for parts in product(*options):
    total=sum(len(a) for a,b in parts)
    if total>=len(Q[0]):kind='higher'
    if len({i for a,b in parts for i in a})==total==len(Q[0]) and len({i for a,b in parts for i in b})==len(Q):
     kind='direct' if all(len(l)==1 for l in options) else 'direct?';break
   key=code.split('.')[0],kind
   counts[key]+=1
   if counts[key]==1:print(i,code,kind,j,k,h,options)
 print(counts)
if __name__=='__main__':test()
