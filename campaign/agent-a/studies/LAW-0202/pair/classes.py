from collections import Counter,defaultdict
from itertools import product
def count(k):
 words=defaultdict(Counter)
 for steps in product(range(8),repeat=k):
  x=[0]*4
  edges=Counter()
  for i in steps:
   j=i//2
   if i%2:x[j]-=1
   edges[(*x,j)]+=(-1)**i
   if i%2==0:x[j]+=1
  words[tuple(x)][tuple(sorted((e,v) for e,v in edges.items() if v))]+=1
 assert sum(sum(w.values()) for w in words.values())==8**k
 return sum(max(w.values()) for w in words.values())
if __name__=='__main__':
 for k in [2,4,6]:
  a=count(k)
  print(k,a,8**k,a/8**k)
